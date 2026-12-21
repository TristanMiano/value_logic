"""C009, exploratory weighted challenge and two signed lottery prices."""
import sys
from pathlib import Path
import numpy as np
from common import table, stamp
from clinic import papers, MEASURES, ROLES, TASKS, draw, center, panel, fit, menu, binary
from contrast import HALF_DISTANCE, gram
from settle import loss

BITS = (0, 2, 4, 6, 8, 10, 12)


def elicit(y, mass, bits):
    z = binary(y/mass, bits)
    bound = mass*2/2**bits
    assert np.max(abs(z*mass-y)) <= bound+1e-10
    return z*mass, bound


def trial(seed):
    k, x, p, hp, y = papers(seed)
    results = []
    n = 1024
    for measure in MEASURES[:2]:
        hx = panel(draw(seed, 4, measure), measure, x)
        f = np.c_[hx, hp, k]
        w = fit(f, y).T
        ballot = menu(1.)
        micro = ballot[:, 0]-ballot[:, 1]
        old = w@micro.T
        rng = draw(seed, 514, n)
        sign = np.tile([-1., 1.], n//2)
        context = np.repeat(k[rng.integers(len(k), size=n//2)], 2, 0)
        chance = hx.mean()+HALF_DISTANCE*sign
        p2 = .5-.05*sign
        f2 = np.c_[chance, p2, context]
        seal = rng.random(n) < chance
        win = rng.random(n) < p2
        y2 = np.c_[seal, win, context]@TASKS.T
        truth = sign@y2/n
        g, g2 = gram(f), gram(f2)
        cross = center(f2).T@center(y2)
        gap = f2.mean(0)-f.mean(0)
        pay_gap = y2.mean(0)-y.mean(0)
        quotes = []
        mass = abs(hx-hx.mean()).sum()/2
        for l in BITS:
            h = 2.**(-l)
            adjustment = h*n*len(f)/(h*n+len(f))
            total = g+h*g2+adjustment*np.outer(gap, gap)
            out = g@w.T + h*cross+adjustment*np.outer(gap, pay_gap)
            u = np.linalg.solve(total, out).T
            z, v = w@g[0], u@total[0]
            den = h*n*HALF_DISTANCE
            new_mass = mass+den/2
            assert np.allclose((v-z)/den, truth, atol=1e-10)
            final = u@micro.T
            row = [loss(old, final).mean(-1), abs(old-final).max(-1),
                   1.*((old[:, 2] < -.08) & (final[:, 2] >= -.08)),
                   1.*(old[:, 2] < -.08), final[:, 2]]
            for bits in (12, 12+l):
                a, e1 = elicit(z, mass, bits)
                b, e2 = elicit(v, new_mass, bits)
                inferred = (b-a)/den
                err = (e1+e2)/den
                assert np.max(abs(inferred-truth)) <= err+1e-12
                row.extend([np.full(len(w), err), abs(inferred-truth), 1.*(inferred > err)])
            quotes.append(np.stack(row, -1))
        results.append(np.stack(quotes))
    return np.stack(results)


def main(out):
    seeds = np.arange(212000, 212512)
    data = np.stack([trial(seed) for seed in seeds])
    fields = ('drift', 'max_price_change', 'lost', 'prevalence', 'after',
              'radius', 'mae', 'power', 'adaptive_radius', 'adaptive_mae', 'adaptive_power')
    stamp(out, 'gentle', data=data, seeds=seeds)
    rows = [dict(registry=m, bits=12+b, weight=2.**(-b), task=role,
                 **dict(zip(fields, data[:, i, j, k].mean(0))))
            for i, m in enumerate(MEASURES[:2]) for j, b in enumerate(BITS)
            for k, role in enumerate(ROLES[:2])]
    table(out, 'gentle', rows)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
