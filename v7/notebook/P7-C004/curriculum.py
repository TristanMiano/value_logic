"""Learn rewards from their students' outcomes. P7-C004, Codex (GPT-6).

The elementary teacher predicts a scalar from the board after a legal move.
Every tested combination is the exact linear ridge fit for that composite
reward, by linearity in the training targets. A future user can learn to
oppose it. A separate test lets the teacher choose the action itself.
"""
from pathlib import Path
import numpy as np
from numpy.linalg import solve
from prizes import BASIS, FAMILIES
from motifs import local


def difference(x):
    return x[..., 0, :]-x[..., 1, :]


def whiten(x):
    return x.std(axis=(0, 1), dtype=np.float64).clip(min=1.e-5)


def operator(x, y, reg):
    gram = x.T @ x
    return solve(gram+reg*np.trace(gram)/len(gram)*np.eye(len(gram)), x.T@y)


def train(y, b, reg=.03, kind='all', common=None):
    sb = whiten(b) if common is None else common
    u = local(y, kind)
    sx = whiten(u)
    v = difference(u)/sx
    # Minimize contrast error. Any mixture coefficient vector can be
    # multiplied into this map before or after solving the normal equations.
    return operator(v, difference(b)/sb, reg)/sx[:, None], sb


def teach(x, beta):
    return (x @ beta).astype(np.float32)


def unit(a):
    return a/np.maximum(1.e-12, np.linalg.norm(a, axis=-1, keepdims=True))


def reader_pay(t, y, train, goal, reg=.15):
    return .5*(np.sign(t @ operator(train, goal, reg))*y).mean(0)


def single(x):
    return np.eye(x.shape[1], dtype=np.float32)


def trial(v, data, jobs=False):
    # Later prizes, repeated choices and the teacher's own sign of preference.
    # Students fit only an orientation. The magnitude of the slope cancels.
    train, goals, test, payoff = data
    signs = np.sign(v @ (train.T @ goals))
    gain = (np.sign(v @ test.T) @ payoff)*(.5/len(test))
    val = signs * gain
    if jobs:
        return val, signs
    return val.mean(1)


def random_lesson(rng, size, width):
    return unit(rng.normal(size=(size, width))).astype(np.float32)


def discover(data, rng, pop=48, ages=20, fixed=False, score=trial):
    """Independent restarts. Compare sustained selection with equal-budget random search."""
    d = data[0].shape[1] if isinstance(data[0], np.ndarray) else data[0][0].shape[1]
    pool = random_lesson(rng, pop, d)
    past = []
    for t in range(ages):
        gain = score(pool, data)
        ix = np.argsort(-gain, kind='stable')[:pop//6]
        best = pool[ix[0]].copy()
        past.append((best, gain[ix[0]]))
        if t+1 == ages:
            break
        old = pool[ix]
        fresh = random_lesson(rng, pop, d)
        if fixed:
            pool = fresh
            continue
        parents = old[rng.integers(len(old), size=pop)]
        scale = (rng.uniform(.2, 1., (pop, 1)) * (1.7*(.07**(t/max(1, ages-1))))).astype(np.float32)
        pool = unit(parents + scale*fresh)
        pool[:2] = old[:2]
        pool[-4:] = fresh[-4:]
    order = np.argmax([v[1] for v in past])
    return past[order][0], past


def read(work, n, k, kind='all'):
    """Two teachers with the same reward units on a common test and new students."""
    with np.load(Path(work)/'paired'/str(n)/str(k)/'sample.npz') as raw:
        x = difference(local(raw['y'], kind))
        b = difference(raw['b'])
        y = difference(raw['price'])
        coefficients, sb = train(raw['ya'], raw['ba'], kind=kind)
        alt, _ = train(raw['yb'], raw['bb'], kind=kind, common=sb)
        return teach(x, coefficients), teach(x, alt), y, (b/sb).astype(np.float32), x


def section(signal, price, family, count=256, first=256):
    """Family indices select complete groups of 12 jobs."""
    cols = np.concatenate([np.arange(i*12, (i+1)*12) for i in family])
    sub = np.ascontiguousarray(price[:, cols])
    return signal[:count], sub[:count], signal[first:], sub[first:]


def overlap(u, v):
    return float(np.dot(u, v)/(np.linalg.norm(u)*np.linalg.norm(v)))


def policy(codes, a, b):
    u, v = np.sign(codes @ a), np.sign(codes @ b)
    return float(.5+.5*(u*v).mean())


def develop(work, n, k, t=201):
    src, _, goals, _, _ = read(work, n, k)
    test, rep, pay, realized, x = read(work, n, k+1)
    sold = section(src, goals, range(8))
    grade = section(test, pay, range(8))
    select = {}
    path = []
    for a, label in enumerate(('broad', 'region', 'path', 'blind', 'territory', 'new')):
        rng = np.random.default_rng([t, n, k, a])
        if label == 'new':
            draw = section(rep, pay, range(8))
        else:
            draw = section(src, goals, {'region': [0], 'path': [4], 'territory': range(4)}.get(label, range(8)))
        rule, hist = discover(draw, rng, fixed=label == 'blind')
        select[label] = rule
        path.append((rule, hist))
    e = single(test)
    choices = np.stack([*list(select.values())[:-1], *e])
    values = trial(choices, grade)
    original = trial(choices, sold)
    same = (test[256:]@choices.T * (rep[256:]@choices.T) > 0).mean(0)
    print(n, k, 'search gain', np.round(original[:5]*1e3, 2), 'test', np.round(values[:5]*1e3, 2),
          np.round(same[:5], 3))
    print('standards', np.round(values[5:10]*1e3, 3), BASIS[np.argmax(values[5:])],
          values[5:].max().round(5), 'all', (1e3*reader_pay(grade[2], grade[3], grade[0], grade[1]).mean()).round(2))
    u, v = select['broad'], select['new']
    print('agreement', round(overlap(u, v),2), round(overlap(test@u, test@v),2),
          round(policy(test, u, v),2), 'payments')
    for w in (u, v):
        print([(BASIS[i],round(float(w[i]),3)) for i in np.argsort(-abs(w))[:7]])


if __name__ == '__main__':
    import sys
    work, *jobs = sys.argv[1:]
    for job in jobs:
        n, k = divmod(int(job), 1000)
        develop(work, n, k)
