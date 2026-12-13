"""Compare advance filing institutions in the frozen board study."""
from collections import OrderedDict
from time import perf_counter
import numpy as np
from boards import N, REF, SEED, cases, cli, features, load_block, FIELD

TRAIN = slice(0, N)
CAL = slice(N, 2*N)
TEST = slice(2*N, 3*N)
VALID = slice(3*N, 3*N+REF)


def distance(X, centers, norm=None):
    if norm is None:
        norm = np.einsum('ij,ij->i', X, X)[:, None]
    return norm + np.einsum('ij,ij->i', centers, centers)[None, :] - 2 * X @ centers.T


def lloyd(X, rng, bits=6, starts=2, steps=26, fit=TRAIN):
    """k-means++ seeds then standard Lloyd with fixed starts, fit data only."""
    X = np.ascontiguousarray(X, dtype=float)
    F = X[fit]
    k = 1 << bits
    best = np.inf
    fnorm = (F*F).sum(1)[:, None]
    for _ in range(starts):
        indices = [rng.integers(len(F))]
        dist = np.full(len(F), np.inf)
        for j in range(k-1):
            dist = np.minimum(dist, np.square(F-F[indices[-1]]).sum(1))
            total = np.cumsum(dist)
            if total[-1] == 0:
                break
            indices.append(np.searchsorted(total, rng.random()*total[-1], side='right'))
        W = F[indices]
        prev = None
        for _ in range(steps):
            d = distance(F, W, fnorm)
            labels = d.argmin(axis=1)
            if np.array_equal(prev, labels):
                break
            prev = labels
            counts = np.bincount(labels, minlength=len(W))
            W = np.zeros_like(W)
            np.add.at(W, labels, F)
            W = W[counts > 0] / counts[counts > 0, None]
        err = distance(F, W, fnorm).min(axis=1).sum()
        if err < best:
            best, centers = err, W.copy()
    return distance(X, centers).argmin(1)


def tree(offers, target, bits=6, fit=TRAIN):
    """Choose the largest reduction in summed squared errors at each node."""
    X = np.ascontiguousarray(offers, dtype=float)
    assert ((X == 0) | (X == 1)).all()
    V = np.ascontiguousarray(target, dtype=float)
    leaf = np.zeros(len(X), dtype=int)
    used = np.zeros(len(X), dtype=int)
    train = np.zeros(len(X), dtype=bool)
    train[fit] = True

    def split(rows, h):
        tr = rows[train[rows]]
        if h == bits or len(tr) <= 1:
            return
        m = X[tr]
        sizes = m.sum(axis=0)
        valid = (0 < sizes) & (sizes < len(tr))
        if not valid.any():
            return
        v = V[tr]
        dots = m.T @ (v-v.mean(axis=0))
        benefit = np.zeros(len(valid))
        benefit[valid] = (dots[valid]**2).sum(1) / (sizes[valid]*(1-sizes[valid]/len(tr)))
        j = np.argmax(benefit)
        if benefit[j] < 1e-12:
            return
        take = X[rows, j].astype(bool)
        used[rows] += 1
        leaf[rows[take]] += 1 << h
        split(rows[~take], h+1)
        split(rows[take], h+1)
    split(np.arange(len(X)), 0)
    assert used.max() <= bits
    # Leaves with early stopping have their remaining (unused) bits padded by 0.
    return leaf


def pilot(rng):
    west = rng.integers(0, 16, size=512)
    broad = rng.integers(0, 48, size=64)
    def freq(seq):
        return np.bincount(seq, minlength=48) / len(seq)
    return dict(west=freq(west[:64]), volume=freq(west), broad=freq(broad),
                oracle=np.ones(48)/48)


def design(work, b, population):
    rng, X, w, u, v = load_block(work, b, population)
    f = pilot(rng)
    old = np.arange(72) % 24 < 16
    u0 = np.median(u[:REF], axis=0)
    v0 = np.median(v[:REF], axis=0)
    u, v = u[REF:], v[REF:]
    board = features(X[REF:])
    occ = board[:, :84]
    A, B = u > u0, v > v0
    Y = OrderedDict()
    Y["old"] = A[:, old]
    Y["opponent"] = B[:, old]
    Y["new"] = A[:, ~old]
    Y["both"] = B[:, ~old]
    Y["cell"] = occ
    Y["uci"] = np.c_[w[REF:] == 1, w[REF:] >= 0]
    return f, Y, board, u[:, old]


def fit_files(b, f, Y, board, values, bits=6):
    # Separate seeds mean rerunning an individual arm does not change others.
    occ = np.array(board[:, :84], dtype=float)
    empty = 1 - (occ[:, :42] + occ[:, 42:])
    raw = np.column_stack([occ, empty])
    j = Y["old"].astype(float)
    q = j * np.sqrt(f["broad"])
    s = (values-values[TRAIN].mean(0))/values[TRAIN].std(0)
    designs = [(z, j * np.sqrt(f[z])) for z in f] + [
        ("levels", s*np.sqrt(f["broad"])), ("occupancy", raw), ("formations", board)]
    for i, (label, mat) in enumerate(designs):
        seed = np.random.default_rng([SEED, b, 900+i, bits])
        yield label, lloyd(mat, seed, bits)
    yield "board_tree", tree(occ, q, bits)
    yield "joint_tree", tree(np.c_[occ, j], q, bits)


def readout(file, targets, cal=CAL, pseudo=2):
    X = np.asarray(targets, float)
    base = X[cal].mean(0)
    count = np.bincount(file[cal], minlength=file.max()+1)
    scores = np.zeros((len(count), X.shape[1]))
    np.add.at(scores, file[cal], X[cal])
    pred = (scores+pseudo*base)/(count[:, None]+pseudo)
    return pred[file], base


def metrics(pred, base, truth, where=TEST):
    obs, q = truth[where], pred[where]
    loss = ((q-obs)**2).mean(0)
    no_file = ((base-obs)**2).mean(0)
    # Average over fees analytically. Missing the correct side after skipping
    # a check is the only other cost, since truth is a deterministic label.
    a = np.minimum(q, 1-q)
    fee = (a*a).mean(0)
    errors = ((1-2*a)*((q > .5) != obs)).mean(0)
    rate = 2*a.mean(0)
    assert np.max(abs(loss - fee - errors)) < 1e-10
    return np.stack([loss, no_file, fee, errors, rate], axis=-1)


def sectors(Y):

    table = {}
    target = []
    size = 0
    for key, arr in Y.items():
        i = np.arange(size, size+arr.shape[1])
        size += len(i)
        table[key] = i
        target.append(arr)
        if key == 'uci':
            table['win'], table['safe'] = i[:1], i[1:]
        elif key == 'cell':
            for j, name in enumerate(['west', 'mid', 'east']):
                table[key+'_'+name] = i[FIELD[:84] == j]
        else:
            for name, group in zip(['west', 'mid', 'east'], np.split(i, 3)):
                table[key+'_'+name] = group
    return np.column_stack(target), table


def evaluate(files, f, Y):
    truth, groups = sectors(Y)
    loss, hold, names, strength, busy = [], [], [], [], []
    for label, file in files:
        pred, base = readout(file, truth)
        # Locked broad-pilot tuning, no external labels or new goal scores.
        arm_loss = ((pred[VALID, :48]-truth[VALID, :48])**2).mean(0)
        hold.append(arm_loss @ f['broad'])
        val = metrics(pred, base, truth)
        loss.append(np.stack([val[i].mean(0) for i in groups.values()]))
        # Dispersion of distinct question benefits, including the unobserved applications.
        strength.append((val[:, 1]-val[:, 0]))
        busy.append([len(np.unique(file[TEST])), np.bincount(file[TEST]).max()/N])
        names.append(label)
    candidates = [i for i, n in enumerate(names) if n in
                  ('occupancy', 'formations', 'board_tree', 'joint_tree', 'levels')]
    selected = min(candidates, key=lambda i: hold[i])
    return dict(names=names, groups=list(groups), loss=np.array(loss), valid=hold,
                selected=selected, effects=np.array(strength), occupancy=busy,
                demand=np.array(list(f.values())))


def run(work, b, population, bits=6):
    t = perf_counter()
    f, Y, board, u = design(work, b, population)
    files = list(fit_files(b, f, Y, board, u, bits))
    assert all(0 <= x.min() and x.max() < 1 << bits for _, x in files)
    result = evaluate(files, f, Y)
    np.savez(work / f'firm_{bits}_{b}.npz', **result,
             codes=np.array([a for _, a in files]).astype(np.uint16))
    print(f"Finished block {b}, bits {bits}, {perf_counter()-t:.2f}s", flush=True)


if __name__ == "__main__":
    work, blocks = cli()
    population = cases(work)
    for b in blocks:
        run(work, b, population)
