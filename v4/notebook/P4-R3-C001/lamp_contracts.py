"""Repairs for changing illumination: physical mixtures, conditional ranges and abstention."""

import numpy as np
from scipy.optimize import linprog

from lamp_transfer import normalize, summarize
from spectral_data import cie_table, paired_lamps


def convex_transfer(train, target, bound):
    # Find the closest physical combination of calibration lamps in a norm
    # that bounds error for the chosen scalar observation.
    n, bands = train.shape
    matrix = np.vstack((np.c_[train.T, -np.eye(bands)], np.c_[-train.T, -np.eye(bands)]))
    sol = linprog(np.r_[np.zeros(n), bound], A_ub=matrix, b_ub=np.r_[target, -target],
                  A_eq=[np.r_[np.ones(n), np.zeros(bands)]], b_eq=[1])
    assert sol.success
    return sol.x[:n]


def error_needed(lamps, outputs, cap):
    # Let k_j / cap_j be the unknown fraction of the maximum score that one
    # input-energy unit in band j could generate.
    rows = lamps * cap
    m = len(rows)
    A = np.c_[np.r_[rows, -rows], -np.ones(2*m)]
    sol = linprog(np.r_[np.zeros(len(cap)), 1.], A_ub=A, b_ub=np.r_[outputs, -outputs],
                  bounds=[(0., 1.)]*len(cap) + [(0., None)])
    assert sol.success
    return sol.fun


def interval(lamps, outputs, query, cap, epsilon):
    rows = np.r_[lamps, -lamps] * cap
    rhs = np.r_[outputs, -outputs] + epsilon
    results = [linprog(s * query * cap, A_ub=rows, b_ub=rhs, bounds=(0, 1)) for s in (1, -1)]
    if results[0].status == 2:
        assert results[1].status == 2
        return None
    assert all(r.success for r in results)
    return results[0].fun, -results[1].fun


def main():
    eye = cie_table("CIE_xyz_1931_2deg.csv", np.arange(380, 781, 4))[:, 1]
    stokes = np.maximum.accumulate(eye[::-1])[::-1]
    covers = {"diagonal": eye, "downshift": stokes}
    radii = {k: [] for k in covers}
    convex_errors, corrected_errors = [], []
    policies = {(k, e): [] for k in covers for e in (.005, .02)}
    needed = []
    for index, groups in enumerate(paired_lamps(), 1):
        x, emission = normalize(groups[0], eye)
        y = emission @ eye
        for name, cap in covers.items():
            radii[name].append(error_needed(x, y, cap))
        for j, lamp in enumerate(x):
            take = np.arange(len(x)) != j
            train, out = x[take], y[take]
            w = convex_transfer(train, lamp, stokes)
            p = w @ out
            convex_errors.append(p - y[j])

            # A diagonal correction estimates the part of the lamp that the
            # physical mixture did not reproduce. Fit it with training rows.
            denom = (train**2).sum(axis=0)
            response = np.divide((train*emission[take]).sum(axis=0), denom,
                                 out=np.zeros_like(denom), where=denom > 0)
            corrected_errors.append(p + (lamp - w @ train) @ (eye * response) - y[j])
            for (kind, eps), cases in policies.items():
                limits = interval(train, out, lamp, covers[kind], eps)
                if limits is not None:
                    lo, hi = limits
                    cases.append((lo, hi, y[j]))
        if len(groups) == 2:
            old_x, old_emission = normalize(groups[1], eye)
            together = np.r_[x, old_x]
            targets = np.r_[y, old_emission @ eye]
            needed.append((index, error_needed(together, targets, stokes)))
    print("Minimum absolute error for all eleven observations per surface")
    for name, values in radii.items():
        print(name, " ".join(f"{v:.5f}" for v in values))
    print("Downshift model on both blocks:", [(i, round(v, 5)) for i, v in needed])
    summarize("convex transfer", convex_errors)
    summarize("convex + residual", corrected_errors)
    print("model epsilon: usable fits /121, held-out readings covered counting their error, "
          "median feasible radius, <=.02-radius offers and their covered count")
    for (kind, eps), cases in policies.items():
        a = np.array(cases).reshape(-1, 3)
        lo, hi, answer = a.T
        radius = (hi-lo)/2
        covered = (lo-eps-1e-7 <= answer) & (answer <= hi+eps+1e-7)
        offer = radius <= .02 + 1e-7
        median = float(np.median(radius)) if len(radius) else float("nan")
        print(f"{kind:9} {eps:.3f}: {len(cases):3d} {int(covered.sum()):3d} "
              f"{median:.5f} {int(offer.sum()):3d} {int((offer & covered).sum()):3d}")


if __name__ == "__main__":
    main()
