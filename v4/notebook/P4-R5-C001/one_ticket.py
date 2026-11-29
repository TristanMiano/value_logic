"""Two routes from a single old payoff schedule to a changed goal."""

import argparse
import json
from pathlib import Path

import atlas
import frozen_boards as board
import numpy as np
import revalue_game as ticket
import torch


def second_moment(raw, variance):
    count, _, _, net, _, square = raw.T
    mass = square - variance*count
    # Constant omitted here is independent of parameters for training and validation.
    return np.column_stack((count, np.zeros_like(count), count, (mass+net)/2, (mass-net)/2,
                            np.zeros_like(count)))


def noise_from_two_groups(ids, true):
    state, _, y = ticket.payments(ids, true, 262144, 563291, False)
    half = len(y)//2
    counts = np.bincount(state[:half], minlength=len(ids))
    baselines = np.bincount(state[:half], weights=y[:half], minlength=len(ids)) / counts
    low, high = np.quantile(baselines, (1/3, 2/3))
    group_score = baselines[state[half:]]
    groups = (y[half:][group_score <= low], y[half:][group_score >= high])
    moments = [np.array([np.mean(g), np.mean(g**3)]) for g in groups]
    diff = moments[1]-moments[0]
    slope = diff[1]/diff[0]
    variance = (slope-1)/3
    # Conditional on the discovery half, the two groups use disjoint fresh payments.
    se = (sum(np.var(g**3-slope*g, ddof=1)/len(g) for g in groups))**.5 / (3*abs(diff[0]))
    return dict(estimated=variance, standard_error=se, group_sizes=list(map(len, groups)),
                mean_difference=diff[0], third_moment_difference=diff[1])


def simplex_rows(z):
    a = np.maximum(z, 0.)
    over = a.sum(axis=1) > 1
    u = np.clip((1+z[over, 0]-z[over, 1])/2, 0, 1)
    a[over] = np.column_stack((u, 1-u))
    return a


def convex_fit(x, moments, tolerance=1e-9):
    count = moments[:, 0]
    A = x.T @ (count[:, None]*x) / len(x)
    b = x.T @ moments[:, 3:5] / len(x)
    L = np.linalg.eigvalsh(A)[-1]
    z = np.zeros_like(b)
    extrap = z.copy()
    t = 1.
    for step in range(1, 30001):
        new = simplex_rows(extrap - (A@extrap-b)/L)
        t2 = (1+(1+4*t*t)**.5)/2
        extrap = new + (t-1)/t2 * (new-z)
        z, t = new, t2
        if step % 100 == 0:
            gradient = A@z-b
            # Convex tangent bound over one independent probability simplex per terminal orbit.
            gap = (gradient*z).sum() - np.minimum(0., gradient.min(axis=1)).sum()
            if gap < tolerance:
                break
    return z, dict(iterations=step, dual_gap=float(gap))


def integer_fit(x, raw, node_limit=5000000):
    count = raw[:, 0]
    design = x * np.sqrt(count)[:, None]
    response = raw[:, 3] / np.sqrt(count)
    # Place most strongly constrained columns near the start of the depth-first search.
    order = np.argsort(np.linalg.norm(design, axis=0))
    Q, R = np.linalg.qr(design[:, order], mode="reduced")
    obs = Q.T @ response
    continuous = np.linalg.solve(R, obs)
    naive = np.clip(continuous.round(), -1, 1)
    def error(z):
        return float(np.sum((R@z-obs)**2))
    z = naive.copy()
    # A bounded nearest-plane pass gives a second complete incumbent.
    for i in reversed(range(len(z))):
        center = (obs[i]-R[i, i+1:]@z[i+1:])/R[i, i]
        z[i] = np.clip(round(center), -1, 1)
    best = min((z.copy(), naive.copy()), key=error)
    for _ in range(20):
        before = error(best)
        for i in range(len(best)):
            center = best[i] - R[:, i] @ (R@best-obs) / (R[:, i] @ R[:, i])
            best[i] = np.clip(round(center), -1, 1)
        if before-error(best) < 1e-12:
            break
    optimum, nodes, exhausted = error(best), 0, True
    def branch(i, paid):
        nonlocal nodes, optimum, best, exhausted
        nodes += 1
        if nodes > node_limit:
            exhausted = False
            return
        if i < 0:
            if paid < optimum:
                optimum, best = paid, z.copy()
            return
        rest = obs[i]-R[i, i+1:]@z[i+1:]
        losses = [(float((R[i, i]*v-rest)**2), v) for v in (-1, 0, 1)]
        for loss, v in sorted(losses):
            if paid+loss > optimum+1e-10 or not exhausted:
                break
            z[i] = v
            branch(i-1, paid+loss)
    branch(len(z)-1, 0.)
    def invert(coeff):
        vector = np.zeros_like(coeff)
        vector[order] = coeff
        return vector
    return invert(continuous), invert(naive), invert(best), dict(complete=exhausted, nodes=nodes,
        reduced_objective=optimum, rounded_objective=error(naive), original_constant=float(response@response-obs@obs))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path)
    parser.add_argument("--output", type=Path, default=Path("one_ticket.json"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    board.acquire(args.cache)
    game = board.game(args.cache)
    K, terminal, true = ticket.terminal_law(game)
    tr, va, te = game["ids"]
    train_raw = ticket.logs(tr, true, 262144, 563291, False)
    val_raw = ticket.logs(va, true, 65536, 563292, False)
    noise = noise_from_two_groups(tr, true)
    out = dict(noise=noise, rows=[], reconstructions=[])
    for variance in (.35**2, noise["estimated"]):
        train_m = second_moment(train_raw, variance)
        val_m = second_moment(val_raw, variance)
        z, info = convex_fit(K[tr], train_m)
        out["reconstructions"].append(dict(method="two_moments_simplex", variance=variance, solver=info,
                                            tickets=ticket.choices(game, te, K@z, true)))
        if variance != .35**2:
            continue
        for seed in atlas.SEEDS:
            for context in ("continued", "board"):
                config = (context, "positive", 2)
                data = K if context == "continued" else game["x"]
                h, D, step = ticket.fit(data, game["ids"], train_m, val_m, config, 5000, seed)
                out["rows"].append(ticket.describe(game, true, h, D, 2, step, config, seed, False))
    continuous, naive, best, info = integer_fit(K[tr], train_raw)
    outcome = terminal[:, 0]-terminal[:, 1]
    out["integer_search"] = info
    out["continuous_endpoint_mae"] = float(np.mean(abs(continuous-outcome)))
    for method, assignment in (("rounded_endpoints", naive), ("integer_least_squares", best)):
        phi = np.column_stack((assignment == 1, assignment == -1))
        out["reconstructions"].append(dict(method=method, wrong_orbits=int(np.sum(assignment != outcome)),
                                            tickets=ticket.choices(game, te, K@phi, true)))
    args.output.write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
