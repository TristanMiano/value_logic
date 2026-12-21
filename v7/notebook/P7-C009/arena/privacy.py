"""P7-C009 arena. Does learning suffice to impose the two-client benchmark?"""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))
from common import child, save_means, grade, table, stamp, check_finite

M = 512
ROLES = ('high', 'low')
MINIMUM = 39/400
DIR = .20


def roster(g, width):
    """Unlabelled service proposals plus raw facts, silence, C and E."""
    probs = g.dirichlet(np.full(width, DIR), size=(M, 2))
    rows = g.multinomial(32, probs)
    rows[:4] = 0
    # Axis 1 ranges over erasure then successful test.
    rows[:4, :, :2] = [
        [[32,0], [0,32]],
        [[32,0], [32,0]],
        [[16,16], [0,32]],
        [[32,0], [16,16]]]
    assert (rows.sum(-1) == 32).all()
    return rows


def prospects(rows):
    # Numerators of joint law, class low/high then report, denominator 6400.
    base = np.einsum('ij,njk->nik', np.array([[87,13],[13,87]]), rows)
    util = np.stack([base[:, 1]-4*base[:, 0], base[:, 0]-4*base[:, 1]])
    full = np.maximum(util,0).sum(-1)
    # Outside lessons for the two owners.
    assert full[0,3] == full[1,2] == 560
    admitted = (full > 624).all(0)
    error = np.minimum(*rows.transpose(1,0,2)).sum(-1)/64.
    assert (error[admitted] <= (.155/3.7 if rows.shape[-1] == 2 else .5-.0975/.35)).all()
    return base.reshape(len(rows),-1)/6400., util/6400., admitted, error


def archive(g, cases, blocks, probs):
    """Payoffs at each signal, with low and high applicants' histories separate."""
    mass = g.multinomial(cases, probs, size=(2, blocks, len(probs)))
    mass = mass.reshape(2, blocks, len(probs), 2, -1)
    return np.stack([mass[0, :, :, 1]-4*mass[0, :, :, 0],
                     mass[1, :, :, 0]-4*mass[1, :, :, 1]])


def decision(outcome, cases):
    policy = outcome > 0
    total = np.maximum(0, outcome).sum(-1)
    yes = 400*total > 39*cases
    return policy, yes


def world(seed, width):
    def rng(i):
        return np.random.default_rng(child(seed, 973, width, i))
    rows = roster(rng(0), width)
    probs, util, possible, err = prospects(rows)
    assert possible[0]
    ceiling = err[possible].max()
    small = archive(rng(1), 64, 1, probs)
    group = archive(rng(2), 2048, 8, probs)
    levels = [('small', small, 64, 1),
              ('medium', group[:, :1], 2048, 1),
              ('pool', group.sum(1, keepdims=True), 16384, 1),
              ('screen', group, 2048, 6)]
    # Tie ordering common to all designs, unaffected by actual demand.
    order = rng(3).permutation(M)
    results = {}
    for j, (tag, out, n, required) in enumerate(levels):
        plans, take = decision(out,n)
        admitted = (take.sum(1)>=required).all(0)
        feasible = order[admitted[order]]
        ok = len(feasible)>0
        if ok:
            a = feasible[np.argmax(err[feasible])]
            consent = take[:, :, a]
            benefits = (plans[:, :, a]*util[:, a][:, None]).sum(-1)-MINIMUM
            earn = (benefits*consent).sum(1)/consent.sum(1)
            new = archive(rng(4+j), 2048, 32, probs[[a]])
            use, accept = decision(new,2048)
            reassessed = (use[:, :, 0]*util[:, a][:, None]).sum(-1)-MINIMUM
            renewal = accept[:, :, 0].all(0).mean()
            newnet = (accept[:, :, 0]*reassessed).mean()
            fair = possible[a]
            privacy = err[a]
        else:
            earn = np.zeros(2)
            privacy = renewal = fair = newnet = 0.
        results[tag] = dict(seed=seed, symbols=width, market=tag,
                sale=ok, offered=admitted.sum(), supported=possible.sum(), private=privacy,
                beyond=privacy>(.155/3.7 if width==2 else .5-.0975/.35),
                best=ceiling, qualified=fair, renew=renewal,
                high=earn[0], low=earn[1], surplus=earn.mean(), new_net=newnet)
    return results


def run(out):
    seeds = np.arange(422000,422256)
    rows, pairs = [], []
    for seed in seeds:
        b, t = (world(seed,width) for width in (2,3))
        rows.extend([*b.values(),*t.values()])
        pairs.append([b['small']['beyond'], b['small']['private']-b['pool']['private'],
                    t['pool']['private']-b['pool']['private'],
                    int(b['pool']['qualified'])-int(b['small']['qualified']),
                    b['pool']['renew']-b['small']['renew'],
                    int(b['screen']['qualified'])-int(b['pool']['qualified']),
                    int(t['screen']['qualified'])-int(t['pool']['qualified']),
                    t['screen']['private']-b['screen']['private'], t['screen']['surplus'],
                    t['pool']['private']-t['screen']['private']])
    save_means(out, 'privacy', rows, ('symbols','market'))
    labels = 'sparse exposed paradox knowledge renewal gate extra privacy welfare tradeoff'.split()
    limits = [.75,.065,.10,.22,.25,.15,.15,.09,.003,.005]
    check_finite(pairs)
    assert len(labels)==len(limits)==len(pairs[0])
    grade(out, 'privacy_tests', [(k,col,'>',c)
          for k,col,c in zip(labels,np.asarray(pairs).T,limits)], keys=seeds)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
