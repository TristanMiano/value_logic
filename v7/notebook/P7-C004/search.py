"""Three schools for one pupil, then erase all records and search again."""
import sys
from pathlib import Path
import numpy as np
from curriculum import (section, trial, unit, overlap, policy, operator, reader_pay,
                        single, random_lesson, discover)
from prizes import BASIS, FAMILIES

SECTORS = {'broad': range(8), 'space': range(4), 'process': [4]}
METHODS = ('selected', 'blind', 'one', 'broken', 'winner', 'border', 'named',
           'typical', 'component', 'factual', 'random', 'first')
ALL = (*METHODS, 'vector15', 'vector19', 'copy')
COMPARISONS = ('genes', 'stakes', 'prediction', 'decision', 'unoriented',
               'stable', 'stable_sign', 'preference', 'strength', 'success')
SIZES = (6, 8, 10)


def get(work, suite, n, k):
    with np.load(Path(work)/suite/str(n)/str(k)/'linear.npz') as f:
        return dict(f)


def suite(work, k):
    return [get(work, 'basic', n, k) for n in SIZES]


def panels(source, goals):
    return tuple(section(site['signal'], site['target'], goals) for site in source)


def value(pop, data):
    return np.mean([trial(pop, school) for school in data], 0)


def eigen(pack, outcome=False):
    """Leading consequence-prediction covariance. No knowledge of test tasks."""
    matrices = []
    for x, y, t, u in pack:
        if outcome:
            delta = np.vstack([x,t])
            z = delta.T @ delta/len(delta)
        else:
            # Squared covariance with the known discovery outcomes.
            delta = np.vstack([x, t])
            goal = np.vstack([y,u])
            moments = delta.T @ goal/len(goal)
            z = moments @ moments.T/len(goal.T)
        matrices.append(z)
    return np.linalg.eigh(np.mean(matrices, 0))[1][:,-1]


def train_pool(source, rng, label, ages=20):
    pack = panels(source, SECTORS[label])
    # First school tells the input dimension to discover, irrespective of count.
    def search(pack, fixed=False):
        return discover(pack, rng, ages=ages, fixed=fixed, score=value)
    named = single(pack[0][0])
    wins = value(named, pack)
    best = named[np.argmax(wins)]
    selected, path = search(pack)
    blind, _ = search(pack, True)
    one, _ = search((pack[1],))
    shifted = [(s[0], s[1], s[2], rng.permutation(s[3])) for s in pack]
    broken, _ = search(shifted)
    return np.stack([selected, blind, one, broken, named[0], named[4], best,
                     named[rng.integers(len(named))], eigen(pack), eigen(pack, True),
                     random_lesson(rng, 1, len(best))[0], path[0][0]]), np.array([w[0] for w in path])


def orientation(v, data):
    x, y, z, out = data
    trained = v @ (x.T@y)
    other = v @ (z.T@out)
    return np.sign(trained), np.sign(other)


def compare_rules(a, b, test):
    y, z, p = (test[t] for t in ('signal', 'repeat', 'physical'))
    result = []
    def dot(q, r):
        return np.sum(unit(q.T)*unit(r.T), axis=-1)
    def match(q, r):
        return .5+.5*np.mean(np.sign(q)*np.sign(r), axis=0)
    u = y@a.T
    t = y@b.T
    alt = z@a.T
    common = match(u,t)
    score = p[:, 0:1]
    result = [dot(a.T, b.T), dot(p@a.T, p@b.T), dot(u, t), common,
              np.maximum(common, 1-common), dot(u, alt), match(u, alt),
              dot(u, p@a.T), np.std(u, axis=0), dot(u, score)]
    return np.stack(result, axis=-1)


def grade(v, test, count=256, repeat=False):
    x = test['repeat' if repeat else 'signal']
    y = test['target']
    data = section(x, y, range(9), count=count)
    single_price, orientation = trial(v, data, True)
    train, goals, query, pay = data
    many = [reader_pay(query, pay, train, goals, factor) for factor in (.15, 18.75)]
    copy = .5*(np.sign(query[:, :1])*pay).mean(0)
    return np.vstack((single_price, *many, copy)).reshape(-1, 9, 12).mean(-1)


def experiments(work, i, root=895):
    seed = np.random.default_rng([root, i])
    packs = [suite(work, 10+i), suite(work, 22+i)]
    q = 44+2*i
    results = {}
    for label in SECTORS:
        full = [train_pool(d, seed, label) for d in packs]
        v = np.stack([x[0] for x in full])
        paths = np.stack([x[1] for x in full])
        rates = np.stack([value(option, panels(d, SECTORS[label]))
                          for option, d in zip(v, packs)])
        tests, diagnostics, curve = [], [], []
        for n in (8, 12):
            hold = [get(work, 'paired', n, q+j) for j in range(2)]
            tests.append(np.stack([[grade(option, test, count) for count in (32,256)]
                                   for option, test in zip(v, hold)]))
            curve.append(np.stack([trial(path, section(test['signal'], test['target'], SECTORS[label]))
                                   for path, test in zip(paths, hold)]))
            diagnostics.append(np.stack([compare_rules(v[j], v[1-j], test)
                                         for j, test in enumerate(hold)]))
        results.update({label+tag: a for tag, a in
                        [('w',v), ('train',rates), ('grade',tests), ('old',curve),
                         ('diagnostics',diagnostics)]})
    dest = Path(work)/'outer'
    dest.mkdir(exist_ok=True)
    np.savez(dest/f'{i}.npz', **results)


if __name__ == '__main__':
    work, *jobs = sys.argv[1:]
    for i in jobs:
        experiments(work, int(i))
