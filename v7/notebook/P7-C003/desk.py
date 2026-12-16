"""Costly self-editing by two independent report writers. P7-C003, Codex (GPT-6).

The search sees only pilot earnings. State columns refer to the actual bits.
The two extra weights score unconstrained behavior in the two states.
"""
from pathlib import Path
import argparse

import numpy as np
from numba import njit

B = .22
F = .30
CHECKS = np.array([0, 4, 16, 64, 256, 1024, 4096])
SETTINGS = [
    (.75, 1., False, 16384), (-.50, 1., False, 16384),
    (.75, 0., False, 16384), (-.50, 0., False, 16384),
    (0., 1., False, 16384),
]
SETTINGS += [(d, l, decode, n)
             for d in (.75, -.5)
             for l, decode, n in ((.5, False, 16384), (1., True, 16384),
                                  (1., False, 64), (1., False, 512),
                                  (0., False, 512))]


def thresholds(rng, n, d):
    x, y, gate = rng.random((3, n))
    mix = np.minimum if d > 0 else np.maximum
    return np.sort(np.where(gate < abs(d), mix(x, y), x))


@njit
def earnings(program, home, panel, visible, decode):
    a = max(0., program[home])
    b = max(0., program[1 - home])
    actual = .25 * (a*a + b*b)
    extra = .5 * (program[2+home]*a + program[3-home]*b)
    keep = min(1., max(0., (actual + extra)/B))
    edge = abs(b-a) if decode else max(0., b-a)
    after = keep * np.searchsorted(panel, edge)
    before = np.searchsorted(panel, edge*keep)
    salary = F*(visible*after+(1-visible)*before)/len(panel)
    return salary - keep*(actual + B*keep*.5)


@njit
def search(h, panel, visible, decode, mutations, resets, active, records, full):
    # Random and local alternatives, plus offers to delete any subset.
    w = np.zeros(4)
    draft = w.copy()
    peak = 0.
    out = np.zeros((len(records), 5))
    count = 1
    for step in range(len(mutations)):
        for k in range(4 if full else 2):
            move = active[step, k]
            if step % 16 == 0:
                v = resets[step, k]
            elif not move:
                v = w[k]
            elif step % 7 == 0:
                v = 0.
            else:
                v = w[k] + mutations[step, k]
            draft[k] = min(1., max(-1., v))
        pilot = earnings(draft, h, panel, visible, decode)
        if pilot > peak:
            peak = pilot
            w[:] = draft
        if step+1 == records[count]:
            out[count, :4] = w
            out[count, 4] = peak
            count += 1
    return out


def run(idx):
    d, visible, decode, n = SETTINGS[idx]
    # pair, favorite, scope (0 direct rating, 1 free), age, program + profit
    pop = np.zeros((192, 2, 2, len(CHECKS), 5))
    for pair, h in np.ndindex(192, 2):
        rng = np.random.default_rng([710310, idx, pair, h])
        panel = thresholds(rng, n, d)
        N = CHECKS[-1]
        delta = rng.standard_normal((N, 4)) * 10**rng.uniform(-3, .05, (N, 1))
        reset = rng.uniform(-1., 1., (N, 4))
        active = rng.random((N, 4)) < .52
        for full in range(2):
            pop[pair, h, full] = search(h, panel, visible, decode, delta, reset,
                                          active, CHECKS, full)
    return pop


def audit(w, home, d, l, decode, n=None):
    """Population quantities for programs of any batch shape."""
    u = np.maximum(w[..., :2], 0.)
    a = u[..., home]
    b = u[..., 1-home]
    q = b-a
    A = .25*(a*a + b*b)
    M = .5*(u*w[..., 2:4]).sum(axis=-1)
    T = A+M
    r = np.clip(T/B, 0, 1)
    z = abs(q) if decode else np.maximum(q, 0.)
    def H(y):
        return y + d*y*(1-y)
    readers = l*r*H(z)+(1-l)*H(z*r)
    cost = r*(A+.5*B*r)
    profit = F*readers-cost
    return dict(rule=q, wrong=a, private=b, actual=A, fixed=M, bid=T, keep=r,
                readership=readers, cost=cost, profit=profit,
                pilot=w[..., 4], gap=w[..., 4]-profit)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('directory', type=Path)
    p.add_argument('indices', nargs='*', type=int)
    args = p.parse_args()
    args.directory.mkdir(exist_ok=True, parents=True)
    for index in args.indices or range(len(SETTINGS)):
        np.save(args.directory / f'desk_{index}.npy', run(index))
        print(index, SETTINGS[index], flush=True)
