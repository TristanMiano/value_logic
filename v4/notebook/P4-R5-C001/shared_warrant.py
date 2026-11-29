"""Purchase interval-valued W4 plan prices to license an implication on a menu region."""

import argparse
import json
from pathlib import Path

import atlas
from archive import SCALES, targets
from local_implication import SLICES, SQUARE, distance, fail, line, physical
from price_geometry import load_model
import numpy as np
from scipy.stats import qmc


ERROR = .008
COUNTS = (1, 4, 8, 16)
RADIUS = .05


def box_effect(a, q, radius, registered):
    low = np.maximum(0., q-radius)
    high = np.minimum(1., q+radius)
    dist = np.maximum(abs(a[:, None]-low), abs(a[:, None]-high))
    metric = dist[:, :, 0] if registered else dist.max(axis=2)
    slope = .35 if registered else .75
    return metric[:, :, None]*np.array([0., slope, slope])


def fee(z):
    return .4*z[:, [-1]]*np.array([0., 1., 1.])


def permit(lo, hi, hurdle, shared=True):
    # The shared case quote X must satisfy S < X <= J at once.
    top = np.minimum(hi[:, 1], hi[:, 2]) if shared else hi[:, 1]
    return (lo[:, 1] > hi[:, 2]) | (top <= lo[:, 0]+hurdle)


def available(a, receipts, q, radius, registered):
    bound = box_effect(a, q, radius, registered)
    quotes = receipts+fee(a) if registered else receipts
    lo = (quotes[:, None, :]-ERROR-bound).max(0)-1e-12
    hi = (quotes[:, None, :]+ERROR+bound).min(0)+1e-12
    hurdle = .4*np.maximum(0., q[:, 1]-radius) if registered else 0.
    return lo, hi, hurdle


def menus(file, dj, points):
    return np.column_stack((np.tile(file,(len(points), 1)), .2+.7*points[:, 0],
                            np.full(len(points), dj), .4*points[:, 1]))


def choose(method, indices, a, observed, predicted, gross, design, radii):
    seen = a[indices]
    gaps = abs(a[:, None]-seen).max(axis=2).min(axis=1)
    if method == "space":
        gaps[indices] = -1
        return int(gaps.argmax())
    if method == "network":
        proposal = predicted + fee(a)
    elif method == "affine":
        hx = np.column_stack((np.ones(len(a)), a[:, 0]-.5))
        slope_fit = np.linalg.lstsq(hx[indices], observed[indices]+fee(seen), rcond=1e-9)[0]
        proposal = hx@slope_fit
    else:
        proposal = gross
    # Only previously audited prices constrain the planner's hypothetical next receipt.
    lowest, highest, _ = available(seen, observed[indices], a, 0., True)
    proposal = np.clip(proposal, lowest, highest)
    lo, hi, hurdle = available(seen, observed[indices], design, RADIUS, True)
    potential_lo = np.maximum(lo, proposal[:, None, :]-ERROR-radii-1e-12)
    potential_hi = np.minimum(hi, proposal[:, None, :]+ERROR+radii+1e-12)
    top = np.minimum(potential_hi[:, :, 1], potential_hi[:, :, 2])
    licensed = (potential_lo[:, :, 1] > potential_hi[:, :, 2]) | (top <= potential_lo[:, :, 0]+hurdle)
    priority = licensed.sum(axis=1).astype(float)+gaps/2
    priority[indices] = -1.
    return int(np.argmax(priority))


def evaluate(file, dj, layers, seed):
    rng = np.random.default_rng(seed)
    a = np.vstack(([.5,.5], qmc.Halton(2, scramble=True, seed=seed).random(64)))
    design = rng.random((512,2))
    radii = box_effect(a, design, RADIUS, True)
    axis = (np.arange(64)+.5)/64
    q = np.array(np.meshgrid(axis, axis)).reshape(2,-1).T
    values = targets(menus(file, dj, a))[:, :3]
    observed = values+rng.uniform(-ERROR, ERROR, values.shape)
    predicted = .5+.5*atlas.forward(layers, menus(file, dj, a)/SCALES)[:, :3]
    p, v = physical(file, dj)
    truth_point = ~((line(q,p)>0) & (line(q,v)<=0))
    true_distance = distance([fail(SQUARE,p,v)], q)
    rows = []
    for method in ("space", "network", "affine", "physical_oracle"):
        ids = [0]
        while len(ids) <= max(COUNTS):
            if len(ids) in COUNTS:
                for r in (0., RADIUS):
                    for reg in (False, True):
                        low, high, fee_min = available(a[ids], observed[ids], q, r, reg)
                        joint = permit(low,high,fee_min)
                        separate = permit(low,high,fee_min,False)
                        gold = truth_point if r == 0 else (true_distance+1e-10 >= r)
                        assert not np.any(joint & ~gold) and not np.any(separate & ~joint)
                        rows.append(dict(method=method,audits=len(ids),radius=r,known_fee=reg,
                                         joint=float(joint.mean()),separate=float(separate.mean()),
                                         actually_safe=float(gold.mean())))
            if len(ids) == max(COUNTS):
                break
            idx = choose(method, ids, a, observed, predicted, values+fee(a), design, radii)
            ids.append(idx)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("shared_warrant.json"))
    args = parser.parse_args()
    data = []
    for j, seed in enumerate(atlas.SEEDS):
        layers = atlas.affines(load_model(args.cache, "deep", seed, "full"))
        for i,(name,file,dj) in enumerate(SLICES):
            data.append(dict(seed=seed, case=name,
                             rows=evaluate(file, dj, layers, 9831+11*i+763*j)))
    args.output.write_text(json.dumps(data, indent=2)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
