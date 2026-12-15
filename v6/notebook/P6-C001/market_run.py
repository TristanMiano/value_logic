"""Train from scratch, preserve seed-level summaries, or reproduce from fits.

Use --out outside the notebook. The frozen measurements are market.csv.
Run market_summary.py for statistics and the prespecified primary indicator.
"""
from pathlib import Path
import argparse
import csv
import os
for name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np
from market import (Spec, Fit, inputs, target, rates, at, rotation, init_params,
                    directions, group_response, fit_many, unscale)
from market_tests import (discover, market_test, mirror_test, single_change, graft, gate,
                          loss, check)
from merge import groups_from_planes

CONDITIONS = {"review": ("one", "review"), "pair": ("both", "review"),
              "duplicate": ("dup", "review"), "direct": ("one", "direct"),
              "gross": ("one", "gross"), "policy": ("one", "policy")}
FIRST = 61001
N = 64


def old_cost_grid(w, count):
    """Unlabeled lawful inversion on a fixed .05-ish probability grid."""
    centers = np.linspace(.08, .92, 17)
    grid = np.stack(np.meshgrid(*[centers]*3), -1).reshape(-1, 3)
    prices = np.arange(1, count + 1)/(count + 1)
    cols = []
    for k in prices:
        cols.append((grid-k).clip(min=0.) @ w.T - (grid @ w.T-k).clip(min=0.))
    return grid, prices, np.column_stack(cols)


def invert(fit, v, count):
    grid, prices, model = old_cost_grid(fit.spec.w, count)
    y = np.column_stack([fit.predict(at(v, k)) for k in prices])
    # A deterministic first minimum is a valid, sometimes poor tie break.
    score = 2*y @ model.T - (model**2).sum(1)
    return grid[score.argmax(1)]


def ols(a, b, values):
    mean = a.mean(0)
    return (b-mean) @ np.linalg.lstsq(a-mean, values-values.mean(0), rcond=1e-9)[0]+values.mean(0)


def labeled(fit):
    """Equal new supervision for hidden, all old outputs, random, raw, and RBF.

    Include the known price in each readout. The scalar output and price
    also get a flexible 64-center radial basis (centers from calibration).
    """
    seed = fit.spec.seed
    v = np.vstack([inputs(seed, 54+i, 4096, held=bool(i)) for i in range(2)])
    p = v[:, 3:4]
    y = rates(v)
    k = .5 + p[4096:]/2
    def regret(features):
        z = np.column_stack([features, p])
        pred = ols(z[:4096], z[4096:], y[:4096])
        return loss(pred > k, y[4096:], k).mean()
    out = fit.predict(v)
    basis = np.column_stack([out, p])
    basis /= np.maximum(basis[:4096].std(0), 1e-6)
    dist = ((basis[:, None] - basis[None, :64])**2).sum(-1)
    raw = v @ fit.q
    u, b, a, intercept = init_params(fit.spec, 24)
    return {"probe_hidden": regret(fit.hidden(v)), "probe_output": regret(out),
            "probe_rbf": regret(np.column_stack([out, np.exp(-dist/2)])),
            "probe_raw": regret(raw), "probe_random": regret((raw @ u+b).clip(min=0.))}


def audit(fit, name):
    spec = fit.spec
    out = {"seed": spec.seed, "condition": name}
    out.update(labeled(fit))
    v = inputs(spec.seed, 44, 4096, True)
    k = .5+v[:, 3:4]/2
    if spec.task == "policy":
        fee = (.1 + .1*v[:, 5:6])
        margin = target(v,spec.w) - fee
        wrong = ((fit.predict(v) > 0.) != (margin > 0.))
        out["policy_regret"] = (abs(margin)*wrong).mean()
        out["policy_accuracy"] = 1. - wrong.mean()
        out["policy_never"] = margin.clip(min=0.).mean()
        return out
    J, g = discover(fit)
    out.update(market_test(fit, J, g))
    out.update({"ordinary_"+key: val for key,val in market_test(fit, J, g, False).items()
                if key in ("job", "rms", "report_acc", "baseline")})
    out.update(mirror_test(fit, J, g))
    if spec.task == "review":
        out.update(single_change(fit, J, g))
        out.update(graft(fit, g))
        # No grouping of near-coincident activation boundaries.
        _, single = groups_from_planes(fit, radius=0.)
        x = rates(v)
        out["ungrouped"] = loss(gate(fit,v,single[:, :3]), x,k).mean()
        if name == "pair":
            _, d = directions(fit)
            out["direction_job"] = loss(gate(fit,v,d[:, :3]),x,k).mean()
            out["direction_read"] = ((group_response(fit,v)[0][:,:3].clip(0.,1.) - x)**2).mean()/2
        for count in (2, 17):
            q = invert(fit, v[:512], count)
            out[f"grid_{count}"] = loss(q>k[:512], x[:512],k[:512]).mean()
        out["gate_512"] = loss(gate(fit,v[:512],g[:, :3]),x[:512],k[:512]).mean()
    return out


def specs_for(seeds, name):
    return [Spec(s, *CONDITIONS[name]) for s in seeds]


def pack(folder, first, size, name, replay):
    path = folder / f"{name}_{first}.npz"
    specs = specs_for(range(first, first+size), name)
    if replay:
        with np.load(path) as saved:
            arrays = [saved[k] for k in ("u","b","a","intercept")]
            return [Fit(s, rotation(s.seed), *pars) for s, pars in zip(specs, zip(*arrays))]
    fits = [unscale(f) for f in next(fit_many(specs))[1]]
    assert len(fits) == size and all(np.isfinite(f.a).all() for f in fits)
    np.savez_compressed(path, **{key: np.stack([getattr(f,key) for f in fits])
                         for key in ("u","b","a","intercept")})
    return fits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--replay", action="store_true")
    ap.add_argument("--pilot", action="store_true", help="4 development seeds only")
    ap.add_argument("--only", nargs="+", choices=CONDITIONS, default=list(CONDITIONS))
    args = ap.parse_args()
    folder = args.out
    folder.mkdir(parents=True,exist_ok=True)
    for c in ("one","both"):
        check(Spec(22,c))
    start, n, size = (1,4,4) if args.pilot else (FIRST,N,16)
    rows = []
    for name in args.only:
        for first in range(start,start+n,size):
            fs = pack(folder, first, size, name, args.replay)
            for fit in fs:
                rows.append(audit(fit,name))
            print(name, first, "n", size, flush=True)
    with open(folder / ("pilot.csv" if args.pilot else "market.csv"),"w",newline="") as file:
        columns = ["seed", "condition"] + sorted(set().union(*rows)-{"seed","condition"})
        writer = csv.DictWriter(file, columns, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: v if k in ("condition", "seed") else f"{v:.9g}" for k,v in row.items()})


if __name__ == "__main__":
    main()
