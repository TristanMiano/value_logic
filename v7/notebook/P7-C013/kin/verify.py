"""Cross-check all binary rules, optima, table counts and genealogy. Codex (GPT-6)."""
import argparse
import csv
from itertools import product
from math import log, sqrt
from pathlib import Path

import numpy as np

from cases import CASES, GENOMES, MENU, Law, outcomes
from evolve import CONTRASTS, LAST, M, N, T, pairnames, simulate


def rules():
    """Independent enumeration. Index by the two purchases and legal output order."""
    for read_role, read_release in ((0,0), (1,0), (0,1), (1,1)):
        # Sort within a table by treating the first possible reply as the low bit.
        keys = list(product(range(read_release+1), range(read_role+1)))
        for outputs in product((0,1), repeat=len(keys)):
            table = dict(zip(keys, reversed(outputs)))
            yield (read_role, read_release,
                   [table[z*read_release, r*read_role] for z,r in product((0,1), repeat=2)])


CHART = list(rules())


def exact():
    assert len(CHART) == 26
    for g, (u,v,w) in enumerate(CHART):
        assert list(MENU[g]) == [u+2*v]+w
    # Separate integer counts for every writer and reader, including a one-query visit.
    identity = []
    for dec, b, a in product(range(16), range(26), range(26)):
        w = [CHART[a], CHART[b]]
        receipt, outside, audit, role, joint, paid, active, both, same, opposite = [0]*10
        def estimate(s, symbol):
            return int(f'{dec:04b}'[::-1][s*2+symbol]) ^ s
        for state, teacher in product((0,1), repeat=2):
            u, v, table = w[teacher ^ state]
            audit += v
            role += u
            joint += max(u,v)
            message, release = table[teacher], table[2+teacher]
            paid += release
            active += message
            both += message * release
            same += int(estimate(teacher, message) == state)
            opposite += int(estimate(1-teacher, message) == state)
            receipt += int(message == state)
            for job, example in product((0,1), repeat=2):
                guess = estimate(job, example) ^ example ^ message
                outside += int(guess == state)
        assert outside == 2*(same+opposite)
        identity.append((same, opposite, audit, role, joint, active, paid, both, receipt))
    assert len(identity) == len(GENOMES)
    return np.asarray(identity, dtype=float).T/4


def check_laws(folder):
    same,opp,z,r,together,w,release,both,receipt = exact()
    with (folder/'best.csv').open(encoding='utf8') as f:
        rows = {row['case']: row for row in csv.DictReader(f)}
    laws = dict(CASES)
    for i,(jobs,q,m) in enumerate(product((1,2,3,6), (.01,.1,.13,.27,.4,.55,.81,.98),
                                         (.01,.06,.16,.25,.41,.65))):
        laws[f'extra{i}'] = Law(jobs,q,fee=m)
    for key,law in laws.items():
        old = outcomes(law)
        rt = 2.**(-law.jobs)
        correct = (1-law.change)*same + law.change*opp
        fee = law.fee*(r+z if law.split else together)
        net = .75*correct - fee - .32*w*(1-rt) + (law.bonus-.32)*rt*release
        x = (same+opp)/2
        for k,y in dict(A=correct, X=x, F=x==1., H=(receipt==0) | (receipt==1),
                        plus=receipt==1., R=release, W=w, paired=both,
                        role=r, audit=z, fee=fee, net=net).items():
            np.testing.assert_allclose(old[k], y, rtol=0., atol=1e-12)
        d = min(law.change,1-law.change)
        assert correct[x!=1.].max() <= max(.75,1-d)+1e-12
        if not law.split and not law.bonus:
            best = max(.375, .75*(1-d)-(.32*(1-rt)+min(law.fee,.32*rt))/2,
                       .75-law.fee-.16*(1-rt))
            assert abs(best-net.max()) < 1e-12, (key,best,net.max())
        if key in CASES:
            opt = net > net.max()-1e-12
            assert int(rows[key]['count']) == int(opt.sum())
            for name,col in old.items():
                for suffix,fn in [('lo',min),('hi',max)]:
                    assert abs(float(rows[key][f'{name}_{suffix}'])-fn(col[opt])) < 1e-7
    return len(laws)


def check_trial_tables(folder):
    with (folder/'history.csv').open(encoding='utf8') as f:
        late = {row['case']:row for row in csv.DictReader(f) if row['generation']=='late'}
    with (folder/'units.csv').open(encoding='utf8') as f:
        raw = list(csv.DictReader(f))
    with (folder/'comparisons.csv').open(encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    assert len(raw)==N and len(rows)==len(CONTRASTS)
    rad = sqrt(2*log(10/.05)/N)
    for row,label,(k,u,v,margin) in zip(rows,pairnames(),CONTRASTS):
        assert row['test']==label
        counts = [int(r[label]) for r in raw]
        assert all(abs(c)<=8*M*LAST for c in counts)
        mean = sum(counts)/(8*M*LAST*N)
        assert abs(float(late[u][k])-float(late[v][k])-mean) <= 1e-7
        assert abs(mean-float(row['mean'])) <= 1e-7
        assert abs(mean-rad-float(row['lower'])) <= 1e-7
        assert margin==float(row['margin'])
        assert int(mean-rad>margin) == int(row['cleared'])


def tiny_lineage():
    """Independently replay sampling, copying and mutation in three short populations."""
    from bisect import bisect_right
    from itertools import accumulate
    seed, n, m, steps = 503761, 3, 13, LAST
    rng = np.random.default_rng(seed)
    law = CASES['D']
    expected = simulate('D',law,n=n,m=m,seed=seed,generations=steps)[2]
    stats = outcomes(law)
    weights = np.exp(law.selection * stats["net"])
    current = (rng.integers(0,16,(n,m))*676).tolist()
    totals = {k:np.zeros(n) for k in stats}
    flips = list(accumulate(.996**(4-i.bit_count())*.004**i.bit_count() for i in range(16)))
    def decode(card):
        group, pos = divmod(int(card), 16)
        return [0,2,6,10][group] + pos//[8,4,4,1][group]
    for _ in range(steps):
        gaps = rng.exponential(size=(n,m+1))
        immigrants = rng.random((n,m))
        cards = rng.integers(0,64,size=(2,n,m))
        redraw = rng.random((2,n,m))
        mutation = rng.random((n,m))
        new_reader = rng.integers(0,16,size=(n,m))
        for row,pop in enumerate(current):
            cdf = list(accumulate(weights[h] for h in pop))
            targets = list(accumulate(gaps[row]))
            children = []
            for j in range(m):
                old = pop[bisect_right(cdf,targets[j]*cdf[-1]/targets[-1])]
                dec, write = divmod(old,676)
                parts = [write % 26, write // 26]
                for v in range(2):
                    if immigrants[row,j]<.003 or redraw[v,row,j]<.012:
                        parts[v] = decode(cards[v,row,j])
                dec = int(new_reader[row,j]) if immigrants[row,j]<.003 else (
                    dec ^ bisect_right(flips,mutation[row,j]))
                child = dec*676+26*parts[1]+parts[0]
                children.append(child)
                for k,arr in stats.items():
                    totals[k][row] += arr[child]
            current[row] = children
    for k,arr in totals.items():
        np.testing.assert_allclose(arr/(steps*m),expected[k], atol=1e-12, rtol=0.)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('out', type=Path)
    folder = parser.parse_args().out
    n_laws = check_laws(folder)
    check_trial_tables(folder)
    tiny_lineage()
    print(f'{len(GENOMES)} protocols, {n_laws} laws, binary transfer, trial tables, tiny replay OK')
