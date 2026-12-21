"""P7-C008. Recover interval ratios, weight curvature and level differences."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve
from scipy.special import expit
from sklearn.ensemble import ExtraTreesRegressor

from evidence import table, child, grade


def board(root, n, trial, bank):
    with np.load(root/'boards'/str(n)/str(trial)/(bank+'.npz')) as z:
        return z['v'][:, :, 1:3].astype(int)


def conflicts(v, k):
    # Each side's own orientation is already included in its backed-up value.
    w = v[..., k]
    keep = np.prod(w[:, 0]-w[:, 1], axis=1) < 0
    return np.sort(w[keep], axis=1).transpose(0, 2, 1).copy()


def ideal(line, size):
    # Integer score levels and different increasing evaluations on the two sides.
    a, b = line.astype(float).transpose(1, 2, 0)/size
    x = np.sign(a)*np.sqrt(np.abs(a))+.2*a
    y = b+.4*b**3
    odds = np.log((y[1]-y[0])/(1.45*(x[1]-x[0])))
    return odds/.64


def public(rule, t, line, n):
    if rule == 'stakes':
        large = np.diff(line, axis=2).max((1, 2)) > n
        return t * (1+1.2*large)
    if rule == 'odds':
        return t
    # Different and increasing in t. The inverse weighting function is nonlinear in log odds.
    assert rule == 'warp'
    return t + 1.6*np.tanh(1.4*t)


def observations(t, bits):
    if not bits:
        return t
    width = 40./(2**bits)
    return -20 + (np.clip(np.floor((t+20)/width), 0, 2**bits-1)+.5)*width


def main_component(x, y):
    n = int(max(x.max(), y.max()))+1
    g = coo_matrix((np.ones(len(x)), (x, y)), shape=(n, n))
    total, c = connected_components(g, directed=False)
    biggest = np.bincount(c[x]).argmax()
    return c[x] == biggest, total


def fit_differences(u, v, value):
    names, pos = np.unique(np.r_[u, v], return_inverse=True)
    a = pos[:len(u)]
    b = pos[len(u):]
    ii = np.arange(len(a))
    d = coo_matrix((np.r_[-np.ones(len(a)), np.ones(len(b))], (np.r_[ii, ii], pos)),
                   shape=(len(a), len(names))).tocsr()
    h = d[:, 1:]
    theta = np.concatenate([np.zeros_like(value[:1]), spsolve(h.T @ h, h.T @ value)])
    assert np.isfinite(theta).all()
    return names, theta, d @ theta


def triangles(pairs):
    # Return indices of all triples in which two intervals join to the third.
    ins = {}
    ends = {}
    index = {}
    for i, (a, b) in enumerate(pairs.tolist()):
        ins.setdefault(b, []).append((a, i))
        ends.setdefault(a, []).append((b, i))
        index[a, b] = i
    return np.array([(i, j, index[a, c]) for b in ins for a, i in ins[b]
                     for c, j in ends.get(b, ()) if (a, c) in index], dtype=int).reshape(-1, 3)


def calibrate(parts, loglengths):
    q = []
    for intervals, logs in zip(parts, loglengths):
        t = triangles(intervals)
        q.append(logs[t[:, :2]]-logs[t[:, 2, None]])
    b = np.vstack(q)
    if not len(b):
        return 1., 0
    def err(g):
        return np.mean(np.logaddexp(g*b[:, 0], g*b[:, 1])**2)
    res = minimize_scalar(err, method='bounded', bounds=(.12, 3.), options={'xatol': 1.e-11})
    return res.x, len(b)


def recover(pairs, logw, gamma, future):
    (a, b) = pairs.T
    _, y = np.unique(np.r_[a, b], return_inverse=True)
    take, _ = main_component(y[:len(a)], y[len(a):])
    levels, v, _ = fit_differences(a[take], b[take], np.exp(logw[take] * gamma))
    j = np.searchsorted(levels, future)
    available = (levels[j.clip(max=len(v)-1)] == future).all(1)
    # Avoid predicting a conflict with an inverted or zero interval.
    height = np.diff(v[j.clip(max=len(v)-1)], axis=1).ravel()
    return np.log(height.clip(min=1.e-18))/gamma, available & (height > 0), len(levels)


def basis(t, pieces=32):
    # Integrate the local slope from zero. Last slope extends to infinity.
    dz = 8./pieces
    a = np.abs(t)[:, None]-dz*np.arange(pieces)
    a[:, :-1] = a[:, :-1].clip(max=dz)
    return a.clip(min=0) * np.sign(t)[:, None]


def repair(x, y, cutoff):
    # Minimize cycle residual plus adjacent slope roughness. Average slope 1.
    b = basis(cutoff)
    _, _, estimate = fit_differences(x, y, b)
    miss = estimate-b
    k = b.shape[1]
    d = np.diff(np.eye(k), axis=0)
    g = miss.T @ miss/len(b)+1.e-6*d.T @ d+1.e-10*np.eye(k)
    w = np.linalg.solve(g, np.ones(k))
    w = (w / w.mean()).clip(.02, 8.)
    return w/w.mean()


def invert(t, slopes):
    if slopes is None:
        return t
    grid = np.linspace(0., 8., 1+len(slopes))
    val = basis(grid) @ slopes
    r = abs(t)
    assert np.all(np.diff(val) > 0)
    return np.sign(t) * (np.interp(r, val, grid)+(r-val[-1]).clip(min=0)/slopes[-1])


def graph(line, cutoff, future, smooth=False):
    pairs, indices = zip(*(np.unique(line[:, i], axis=0, return_inverse=True) for i in range(2)))
    x = indices[0]
    y = indices[1]+len(pairs[0])
    core, count = main_component(x, y)
    slopes = None
    if smooth:
        slopes = repair(x[core], y[core], cutoff[core])
        cutoff = basis(cutoff) @ slopes
    labels, w, z = fit_differences(x[core], y[core], cutoff[core])
    combined = np.vstack(pairs)[labels]
    old = labels < len(pairs[0])
    parts = combined[old], combined[~old]
    logs = w[old], w[~old]
    gamma, triangles_n = calibrate(parts, logs)
    n = len(future)
    equal = np.ones(n, bool)
    lookup = np.zeros(n)
    for j, (a, values) in enumerate(zip(parts, logs)):
        index = dict(zip(map(tuple, a), values))
        guess = np.array([index.get(tuple(t), np.nan) for t in future[:, j]])
        equal &= np.isfinite(guess)
        lookup += (2*j-1)*guess
    def test(g):
        l, x1, m1 = recover(parts[0], logs[0], g, future[:, 0])
        r, x2, m2 = recover(parts[1], logs[1], g, future[:, 1])
        return r-l, x1 & x2, m1, m2
    extended, ok, m1, m2 = test(gamma)
    forced, ok2, _, _ = test(1.)
    facts = dict(coverage=core.mean(), components=count, triangles=triangles_n,
                 left=m1, right=m2, residual=np.sqrt(np.mean((z-cutoff[core])**2)),
                 gamma=gamma, gamma_error=abs(gamma-.64))
    return ((equal, invert(lookup, slopes)), (ok, invert(extended, slopes)),
            (ok2, invert(forced, slopes)), facts)


def features(line):
    a = line.reshape(len(line), 4)
    d = np.diff(line.astype(float), axis=2).reshape(len(line), 2)
    return np.c_[a, line.mean(2), d, np.log(d), np.log(d[:, 1]/d[:, 0])]


def study(train, future, n, tag, bits, rule, seed):
    true = public(rule, ideal(train, n), train, n)
    z = observations(true, bits)
    (same, h), (ok, recover_z), (known, plain), graph_data = graph(train, z, future)
    out = dict(seed=seed, size=n, target=tag, bits=bits, rule=rule,
               train=len(train), fresh=len(future), **graph_data)
    known_tuples = set(map(tuple, train.reshape(len(train), 4)))
    repeat = np.array([tuple(l) in known_tuples for l in future.reshape(len(future), 4)])
    exact = public(rule, ideal(future, n), future, n)
    def distance(p):
        # Fraction of different decisions at an independently uniform random probability.
        return np.abs(expit(p)-expit(exact))
    basic = features(train)[:, -1]
    fit = np.linalg.lstsq(np.c_[np.ones(len(train)), basic], z, rcond=None)[0]
    base = fit[0]+fit[1]*features(future)[:, -1]
    rf = ExtraTreesRegressor(n_estimators=32, random_state=child(808222, seed, n, tag))
    rf.fit(features(train), z)
    direct = rf.predict(features(future))
    answer = np.where(same, h, np.where(ok, recover_z, direct))
    valid = same | ok
    mask = ~same & ok
    def err(x, selected):
        return distance(x)[selected].mean() if selected.any() else -1.
    out.update(repeat=repeat.mean(), access=same.mean(), extended=valid.mean(),
               added=mask.mean(), unsupported=(~valid).mean(),
               by_paths=err(h, same), via_scores=err(recover_z, ok), new=err(recover_z, mask),
               direct_new=err(direct, mask), direct=distance(direct).mean(), gap=distance(base).mean(),
               error=distance(answer).mean(), improvement=(distance(direct)-distance(answer)).mean(),
               force_one=distance(np.where(known, plain, direct)).mean(),
               estimate_all=distance(np.where(ok, recover_z, direct)).mean())
    if bits:
        (s2, v2), (c2, est2), _, alt = graph(train, z, future, True)
        z2 = np.where(s2, v2, np.where(c2, est2, direct))
        err2 = distance(z2).mean()
        use_direct = alt['residual'] > .04
        use_est = out['residual'] > .025
        out.update(repair=err2, change=out['error']-err2, cycle=alt['residual'],
                   adapted=err2 if use_est else out['error'],
                   final=out['direct'] if use_direct else err2 if use_est else out['error'],
                   fallback=int(use_direct))
    else:
        out.update(repair='', change='', cycle='', adapted='', final='', fallback='')
    return out


def trial(req):
    src, n, t = req
    first = board(src, n, t, 'a')
    second = board(src, n, t, 'study')
    rows = []
    for j in (1, 4):
        a = conflicts(first, j)
        b = conflicts(second, j)
        for bits, rule in ((0, 'odds'), (10, 'odds'), (10, 'warp'), (10, 'stakes')):
            rows.append(study(a, b, n, j, bits, rule, t))
    return rows


def analyze(src, out, sizes, first, last, jobs):
    rows = []
    keys = list(range(first, last))
    reqs = [(src, size, t) for t in keys for size in sizes]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for i, batch in enumerate(pool.map(trial, reqs)):
            rows.extend(batch)
            if i % 8 == 0:
                print(i, flush=True)
    table(out, 'weight_fits', rows)
    qs = []
    for size in sizes:
        for j in (1, 4):
            def val(measure, bits=10, rule='odds'):
                return np.array([r[measure] for r in rows if r['size'] == size and
                                 r['target'] == j and r['bits'] == bits and r['rule'] == rule])
            def q(tag, arr, how, threshold):
                qs.append((f'{size}_{j}_{tag}', arr, how, threshold))
            q('extended', val('extended'), '>', .92)
            q('expanded', val('added'), '>', .03)
            q('curvature', val('gamma_error'), '<', .015)
            q('full', val('by_paths', 0), '<', 1.e-8)
            q('short', val('error'), '<', .003)
            q('better', val('improvement'), '>', .002)
            q('new', val('direct_new')-val('new'), '>', .0015)
            q('known', val('force_one')-val('estimate_all'), '>', .025)
            q('loss', val('improvement', 10, 'warp'), '<', -.01)
            q('return', val('direct', 10, 'warp')-val('final', 10, 'warp'), '>', .002)
            q('safe', val('final', 10, 'stakes')-val('direct', 10, 'stakes'), '<', .003)
            q('local', val('repair', 10, 'stakes')-val('direct', 10, 'stakes'), '>', .005)
    # Full is a roundoff check, not a statistical claim. The gate can also yield exact ties.
    active = [t for t in qs if not t[0].endswith(('_full', '_safe'))]
    assert all(np.ptp(t[1]) > 0 for t in active)
    grade(out, 'weight_checks', active, keys)
    table(out, 'weight_audit', [dict(test=k, limit=h, maximum=x.max(),
                                    passes=int((x < h).sum()), n=len(x))
                                for k, x, how, h in qs if k.endswith(('_full', '_safe'))])


if __name__ == '__main__':
    src, out, a, b, j, *n = sys.argv[1:]
    analyze(Path(src), Path(out), [int(k) for k in n], int(a), int(b), int(j))
