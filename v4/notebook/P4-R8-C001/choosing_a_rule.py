"""Likelihood of actual purchases under rival rule families; fees on new work."""

from functools import cache

import numpy as np

from rule_accounts import (CAP, FAMILY, NATIVE, PRACTICE, ROUTES, appointments,
                           distributions, outside, routed, split_levels, verify_physics)


ACCOUNTS = tuple((u, route) for u in FAMILY for route in ROUTES)
VIEWS = ("boards", "ordinary", "unpaired", "joined")
CHECK = (16, 64, 256, 1024, 4096)
SEEDS = (31, 117, 703)


def log_evidence(data, counts=CHECK):
    out = np.zeros((len(VIEWS), len(ACCOUNTS), len(counts)))
    for k, offsets in enumerate(FAMILY):
        scores = np.zeros((len(VIEWS), len(ROUTES), len(data.x)))
        for h in range(len(PRACTICE)):
            ii, = np.where(data.u == h)
            if not len(ii):
                continue
            mass, b, j = distributions(offsets, h)
            x, saved, sale = data.x[ii], data.saved[ii], data.sale[ii]
            board = data.board[ii].clip(min=0)  # masked wherever unavailable
            hit = data.lamp[ii] == 1
            board_score = np.where(saved, np.log(mass[board]), 0)
            for r, route in enumerate(ROUTES):
                marginal, joint = routed(mass, b, j, 9, route)
                title = marginal[x]
                full = joint[board, x] / mass[board]
                title_score = np.where(sale, np.log(np.where(hit, title, 1 - title)), 0)
                cut = np.where(saved, full, title)
                score = np.where(sale, np.log(np.where(hit, cut, 1 - cut)), 0)
                scores[0, r, ii] = board_score
                scores[1, r, ii] = title_score
                scores[2, r, ii] = board_score * (~sale) + title_score * (~saved)
                scores[3, r, ii] = board_score + score
        start = k * len(ROUTES)
        out[:, start:start + len(ROUTES)] = np.cumsum(scores, axis=2)[:, :, np.array(counts) - 1]
    return out


def posterior(logs, max_offsets=3):
    allowed = np.array([len(u) <= max_offsets for u, _ in ACCOUNTS])
    z = np.where(allowed, logs, -np.inf)
    mass = np.exp(z - np.max(z))
    return mass / mass.sum()


def truth_mass(post, offsets, route):
    geom = np.array([u == offsets for u, _ in ACCOUNTS])
    routes = {route}
    if route.startswith("fresh") and tuple(sorted(-k for k in offsets)) == offsets:
        routes = {"fresh", "fresh reversed"}  # equivalent rules at this geometry
    return post[geom].sum(), sum(w for w, (u, a) in zip(post, ACCOUNTS) if u == offsets and a in routes)


def estimate(post, h, width, steps):
    """Predictive mixture updates weights on seeing a board, via joint masses."""
    post = np.where(post > 1e-13, post, 0)
    post /= post.sum()
    m = np.zeros(128)
    b = np.zeros(len(outside(width)))
    j = np.zeros((128, len(b)))
    for k, weights in enumerate(post.reshape(len(FAMILY), len(ROUTES))):
        if not np.any(weights):
            continue
        mass, base, joint = distributions(FAMILY[k], h, width, steps)
        m += weights.sum() * mass
        for w, route in zip(weights, ROUTES):
            if w > 0:
                routed_b, routed_j = routed(mass, base, joint, width, route)
                b += w * routed_b
                j += w * routed_j
    return m, b, j


def regret_paid(cut, chance):
    return (chance**2 + (1 - chance)**2) / 4 - (cut - chance)**2 / 2


def deploy(post, true_offsets, true_route, width, steps, levels):
    results = []
    for h in range(len(PRACTICE)):
        m, ref, j = distributions(true_offsets, h, width, steps)
        b, j = routed(m, ref, j, width, true_route)
        b = b[levels]
        true = j[:, levels] / m[:, None]
        qmass, q0, qj = estimate(post, h, width, steps)
        q0 = q0[levels]
        q = qj[:, levels] / qmass[:, None]
        value = float(np.mean(np.sum(qmass[:, None] * (q - q0)**2, axis=0)) / 2)
        base = float(regret_paid(q0, b).mean())
        full = float(np.mean(np.sum(m[:, None] * regret_paid(q, true), axis=0)))
        keep = np.clip(value / CAP, 0, 1)
        results.append((base + keep * (full - base) - CAP * keep**2 / 2, keep, base, full - base))
    return np.mean(results, axis=0)


def oracle(offsets, route):
    return np.array([float((u, a) == (offsets, route)) for u, a in ACCOUNTS])


def main():
    verify_physics()
    train, held = split_levels()
    for offsets, route in ((NATIVE, "aligned"), (NATIVE, "reversed"),
                           (NATIVE, "fresh"), ((-2, 0, 1), "reversed")):
        for seed in SEEDS:
            data = appointments(CHECK[-1], seed, offsets, route, train)
            logs = log_evidence(data)
            probs = np.array([truth_mass(posterior(logs[-1, :, i]), offsets, route)
                              for i in range(len(CHECK))])
            print("data", offsets, route, seed, "paid boards and joint sales",
                  data.saved.sum(), (data.saved & data.sale).sum(),
                  "true observational class by sample size", np.round(probs[:, 1], 4).tolist())
            if seed == SEEDS[0]:
                print("final views, geometry and full class", {v: np.round(truth_mass(
                    posterior(logs[t, :, -1]), offsets, route), 6).tolist() for t, v in enumerate(VIEWS)})
            if seed == SEEDS[0] and offsets == NATIVE and route in ("aligned", "fresh"):
                options = {"oracle": oracle(offsets, route), "old only": posterior(logs[0, :, -1]),
                           "64 joined": posterior(logs[-1, :, 1]), "4096 joined": posterior(logs[-1, :, -1]),
                           "two-offset limit": posterior(logs[-1, :, -1], 2)}
                for name, post in options.items():
                    for width, steps, levels in ((9,3,held), (11,4,np.arange(len(outside(11))))):
                        res = deploy(post, offsets, route, width, steps, levels)
                        print("deploy", route, name, width, steps, np.round(res, 6).tolist(), flush=True)


if __name__ == "__main__":
    main()
