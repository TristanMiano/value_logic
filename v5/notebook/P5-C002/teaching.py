"""Phase IX teaching intervention. Design commit 60fd2f6e. Codex (GPT-6).

Usage: python teaching.py PATH_TO_POLICY_VALUE_ISOMORPH [--out TEMP.npz]
Inputs come only from pinned Git blobs. No external scripts are executed.
"""
import os
for key in ["OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"]:
    os.environ[key] = "1"

import argparse
import io
from pathlib import Path
import subprocess

import numpy as np
from scipy.stats import t


REV = "29507dd72a325b0ebb82159333ceaf1acc6f4efe"
LINES = np.array([[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]])
EDGES = np.array([(i,j) for i in range(9) for j in range(i+1,9)
                  if abs(i//3-j//3)+abs(i%3-j%3)==1])
NAMES = ("win", "lose", "arbitrary")
TAGS = [(direction, shuffle, pair) for pair in range(2) for shuffle in (0, 1)
        for direction in (-1, 0, 1)]


def archive(root, name):
    data = subprocess.check_output(["git", "-C", str(root), "cat-file", "blob",
                                    f"{REV}:experiments/phase_ix/{name}.npz"])
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        return {k: z[k] for k in z}


def edges(cells):
    left, right = cells[:, EDGES[:,0]], cells[:, EDGES[:,1]]
    return left*(left == right)


class Game:
    """Independent breadth-first enumeration. Codes and order checked against source."""
    def __init__(self):
        powers = 3 ** np.arange(9)
        nodes = [(0,)*9]
        terminal, children = {}, {}
        for n in range(10):
            reachable = set()
            for board in nodes:
                if sum(x != 0 for x in board) != n:
                    continue
                winners = {board[a] for a,b,c in LINES if board[a] and board[a]==board[b]==board[c]}
                if winners or n == 9:
                    terminal[board] = next(iter(winners), 0)
                else:
                    side = (-1)**n
                    for j, old in enumerate(board):
                        if not old:
                            new = board[:j]+(side,)+board[j+1:]
                            children[(board,j)] = new
                            reachable.add(new)
            nodes.extend(sorted(reachable, key=lambda x: (np.array(x)%3) @ powers))
        lookup = {key: j for j, key in enumerate(nodes)}
        assert len(lookup)==len(nodes)==5478 and len(terminal)==958
        self.codes = (np.asarray(nodes)%3)@powers
        self.cells = np.asarray(nodes, dtype=float)
        self.end = np.array([b in terminal for b in nodes])
        self.ply = np.count_nonzero(self.cells, axis=1)
        self.winner = np.array([terminal[b] for b in nodes if b in terminal])
        idx = np.arange(9).reshape(3,3)
        transforms = [np.rot90(a, k).ravel() for a in (idx, idx[:,::-1]) for k in range(4)]
        self.orbit = np.min([np.asarray(nodes)[:,p]%3 @ powers for p in transforms], axis=0)
        self.legal = np.zeros((len(nodes),9), dtype=bool)
        self.child = np.zeros_like(self.legal, dtype=int)
        for (board,j), target in children.items():
            i = lookup[board]
            self.legal[i,j] = True
            self.child[i,j] = lookup[target]
        self.level = [np.flatnonzero((self.ply==i)&~self.end) for i in range(9)]
        self.raw = np.column_stack([self.cells, (-1)**self.ply])
        line_sum = self.cells[:,LINES].sum(axis=2).astype(int)
        self.direct = np.column_stack([self.raw, self.legal, edges(self.cells),
                                       np.eye(7)[3+line_sum].reshape(len(nodes),-1)])

    def rewards(self, block):
        rng = np.random.default_rng([5012, block, 1])
        terminal = self.cells[self.end]
        features = np.column_stack([terminal, edges(terminal)])
        groups = 10*self.winner + self.ply[self.end]
        strata = [np.flatnonzero(groups==j) for j in sorted(set(groups))]
        out = []
        for pair in range(2):
            z = features @ rng.normal(size=21)
            for group in strata:
                z[group] -= z[group].mean()
            z /= max(abs(z))
            shuffled = z.copy()
            for group in strata:
                shuffled[group] = rng.permutation(z[group])
                assert abs(z[group].mean()) < 1e-12
                np.testing.assert_array_equal(sorted(z[group]), sorted(shuffled[group]))
            for x in (z, shuffled):
                out.extend([(s*self.winner+x)/2 for s in (-1, 0, 1)])
        return np.array(out).T

    def labels(self, terminal):
        # At a mover's node the next player is the opponent, hence use
        # that child's value when the mover of interest is second to act.
        play = np.zeros((len(self.codes), terminal.shape[1]))
        wait = np.zeros_like(play)
        sign = (-1)**self.ply[self.end]
        play[self.end] = sign[:,None]*terminal
        wait[self.end] = -play[self.end]
        q = np.zeros((len(play),9,terminal.shape[1]))
        for idx in self.level[::-1]:
            m = self.legal[idx,:,None]
            q[idx] = np.where(m, wait[self.child[idx]], 0.)
            play[idx] = np.where(m,q[idx],-np.inf).max(axis=1)
            wait[idx] = (play[self.child[idx]]*m).sum(axis=1)/m.sum(axis=1)
        return q, play, wait

    def score(self, task, test, choice):
        q, best, _ = task
        # Hold fixed the focal seat. On each turn optimize with the fitted
        # reader if it is focal, and average over the opponent otherwise.
        play = np.zeros_like(best)
        play[self.end] = best[self.end]
        wait = -play.copy()
        for idx in self.level[::-1]:
            to = self.child[idx[:,None],choice[idx]]
            play[idx] = wait[to, np.arange(play.shape[1])]
            opp = self.legal[idx,:,None]
            wait[idx] = (play[self.child[idx]]*opp).sum(axis=1)/opp.sum(axis=1)
        means = []
        for seat in range(2):
            idx = test[self.ply[test]%2 == seat]
            optimal_after = q[idx[:,None],choice[idx],np.arange(play.shape[1])]
            means.append(np.stack([play[idx].mean(axis=0),
                                   (best[idx]-optimal_after).mean(axis=0)]))
        return (means[0]+means[1])/2


def reader(game, train, q, X, penalty=.01):
    center = X[train].mean(axis=0)
    design = (X-center)/np.maximum(.01, X[train].std(axis=0))
    pred = np.full(q.shape, -np.inf)
    ey = np.eye(X.shape[1])*penalty
    for a in range(9):
        idx = train[game.legal[train,a]]
        weights = 1./game.legal[idx].sum(axis=1)
        weights /= weights.sum()
        y = q[idx,a]
        mx, my = weights @ design[idx], weights @ y
        x = design[idx]-mx
        w = np.linalg.solve((x.T*weights) @ x + ey, (x.T*weights) @ (y-my))
        allowed = game.legal[:,a]
        pred[allowed,a] = my+(design[allowed]-mx) @ w
    return pred.argmax(axis=1)


def parts(h, train, w):
    centered = h - h[train].mean(axis=0)
    scores = centered @ w
    b, _, rank, _ = np.linalg.lstsq(scores[train], centered[train], rcond=None)
    kept = scores @ b
    rest = centered-kept
    err = max(abs(kept@w-scores).max(), abs(rest@w).max())
    assert err < 1e-7
    return kept, rest, err, rank


def block_inputs(root, g, block):
    path = f"ordinary/b{block}_s0_i0"
    split = archive(root, path+"/split")
    np.testing.assert_array_equal(split["board_ids"], g.codes)
    part = split["partition"]
    assert all(np.all(part[g.orbit==o]==part[g.orbit==o][0]) for o in np.unique(g.orbit))
    ids = np.flatnonzero((part==0)&~g.end)
    test = np.flatnonzero((part==2)&(g.ply>0)&~g.end)
    train = np.random.default_rng([5012, block, 2]).choice(ids, 128, replace=False)
    weights = archive(root, path+"/q64_640")
    return ids, test, train, weights


def hidden(g, weights, i):
    x = g.raw
    layers = []
    for j in range(4):
        x = np.maximum(0., x @ weights[f"w{j}"][i]+weights[f"b{j}"][i])
        layers.append(x)
    return layers


def run_block(root, g, block):
    ids, test, train, weights = block_inputs(root, g, block)
    task = g.labels(g.rewards(block))
    def evaluate(x):
        return g.score(task, test, reader(g, train, task[0], x))
    out = {}
    for key, x in [("cells",g.raw), ("menu",g.legal.astype(float)), ("direct",g.direct),
                   ("constant", np.zeros((len(g.raw),1)))]:
        out[key] = evaluate(x)
    rand = np.random.default_rng([5012, block, 4])
    x = g.raw
    for _ in range(4):
        d = x.shape[1]
        x = np.maximum(0., x @ (rand.uniform(-1,1,(d,64))/np.sqrt(d))
                       +rand.uniform(-1,1,64)/np.sqrt(d))
    out["untrained"] = evaluate(x)
    proj = np.random.default_rng([5012, block, 3]).normal(size=(64,9))
    checks = []
    for name, i in zip(NAMES,[0,1,14]):
        layers = hidden(g, weights, i)
        w = weights["w4"][i].astype(float)
        h = layers[-1]
        keep, rest, err, rank = parts(h, ids, w)
        other, diff, err0, rank0 = parts(h, ids, proj)
        checks.append([err, rank, err0, rank0])
        scores = h @ w+weights["b4"][i]
        for key, x in [("first",layers[0]), ("fourth",h), ("kept",keep), ("rest",rest),
                       ("rand_kept",other), ("rand_rest",diff), ("scores",scores),
                       ("masked",scores*g.legal)]:
            out[name+"_"+key] = evaluate(x)
    oracle = g.score(task,test,np.where(g.legal[:,:,None],task[0],-np.inf).argmax(axis=1))
    assert abs(oracle[1]).max() < 1e-12
    assert max((v[0]-oracle[0]).max() for v in out.values()) < 1e-10
    out["optimal"] = oracle
    return out, np.array(checks)


def compare(data, metric):
    y = {name: arr[:,metric].reshape(-1,2,2,3).mean(axis=1) for name,arr in data.items()}
    def avg(key):
        return (y["win_"+key]+y["lose_"+key])/2
    role = y["win_kept"]-y["lose_kept"]
    d = avg("kept")-avg("rand_kept")
    r = avg("rest")-avg("kept")
    measures = [((role[:,:,2]-role[:,:,0])/2).mean(axis=1),
                ((d[:,:,2]+d[:,:,0])/2-d[:,:,1]).mean(axis=1),
                r[:,0,1], r[:,0,1]-r[:,1,1]]
    for values in measures:
        n = len(values)
        half = t.ppf(1-.05/8,n-1)*np.std(values,ddof=1)/np.sqrt(n)
        print("mean, interval",*(round(z,7) for z in (values.mean(), values.mean()-half,
                                                         values.mean()+half)))
    if not metric:
        for name,v in y.items():
            print(name, np.round(v.mean(axis=0).ravel(),5))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    g = Game()
    registry = archive(args.root,"registry_ordinary")
    np.testing.assert_array_equal(g.codes[g.end], registry["boards"])
    np.testing.assert_array_equal(g.winner, registry["terminal"][0,:,0])
    np.testing.assert_array_equal(-g.winner, registry["terminal"][1,:,0])
    q, play, wait = g.labels(g.winner[:,None])
    np.testing.assert_allclose([play[0,0],wait[0,0]], registry["optimal_start"][0])
    out, checks = zip(*(run_block(args.root,g,b) for b in range(100,132)))
    data = {name:np.array([o[name] for o in out]) for name in out[0]}
    print("largest discrepancy, minimum rank",np.amax(checks,axis=(0,1)),np.amin(checks,axis=(0,1)))
    compare(data,0)
    print("first decision loss (negative difference is better)")
    compare(data,1)
    if args.out:
        np.savez_compressed(args.out,**data)


if __name__=="__main__":
    main()
