"""Phase 7 game population. Uses the Phase 5 laws, solvers and reader."""
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "v5/notebook/P5-C003/transfer"))
from solve import Game, NAMES
from prizes import teachers
from models import reader, predict

torch.set_num_threads(1)
TASKS = ["outcome", "center", "adjacent own color"]
SIDE = ("+", "-")
BUYERS = [t+s for t in TASKS for s in SIDE]
AUX = ["threat margin", "mixture.0", "lottery.0"]
TEACH = BUYERS + [t+s for t in AUX for s in SIDE]
CANDIDATES = ["cells", "init", "fixed"] + TEACH
M = len(TEACH)


def stream(name, seed, *arm):
    return np.random.default_rng([72911, NAMES.index(name), seed, *arm])


@lru_cache(maxsize=3)
def game(name):
    g = Game(name)
    prize, names = teachers(g)
    r = prize[:, [names.index(key) for key in TEACH]]
    assert np.allclose(r[:, 0::2], -r[:, 1::2])
    universal = g.solve(r, uniform=True)[0]
    optimize = g.solve(r)[0]
    assert np.allclose(universal[:, 0::2], -universal[:, 1::2])
    return g, r, universal, optimize


def split(g, seed):
    # A disjoint pool for teacher, reader, market, test. Never use the initial state.
    rng = stream(g.name, seed, 0)
    p = rng.random(g.orbit.max()+1)[g.orbit]
    pools = []
    for a, b in zip([0, .39, .63, .82], [.39, .63, .82, 1.]):
        ids = np.flatnonzero((p >= a) & (p < b) & (g.step > 0) & (g.num >= 2))
        rng.shuffle(ids)
        pools.append(ids)
    assert sum(map(len, pools)) == len(g.choice)
    return pools


def neural(g, seed, train, goal, width, steps, depth=3, twin=False):
    """Batched independent sources. Paired controls use a negated last layer."""
    # Same architecture and hyperparameters across prizes. No cross-source loss.
    x = torch.tensor(g.raw, dtype=torch.float32)
    w = g.legal/g.num[:, None]
    denom = torch.tensor(w, dtype=torch.float32)
    y = g.scatter(goal)
    ids, nets = [], []
    dims = [x.shape[1]] + [width]*depth + [g.na]
    for j in range(M):
        rng = stream(g.name, seed, 1, j//2 if twin else j)
        ids.append(rng.choice(train, (steps, 96)))
        sizes = zip(dims, dims[1:])
        theta = []
        for i, (f, k) in enumerate(sizes):
            mat = rng.uniform(-f**-.5, f**-.5, size=(f+1, k))
            if twin and j%2 and i == depth:
                mat *= -1
            theta.extend([mat[:-1], mat[-1:]])
        nets.append(theta)
    params = [torch.nn.Parameter(torch.tensor(np.stack(a), dtype=torch.float32))
              for a in zip(*nets)]
    avg = (w[train, :, None]*y[train]).sum(1).mean(0)
    scale = np.sqrt((w[train, :, None]*(y[train]-avg)**2).sum(1).mean(0)).clip(.05)
    y = torch.tensor(((y-avg)/scale).transpose(2,0,1).copy(), dtype=torch.float32)
    ids = torch.tensor(np.array(ids).transpose(1,0,2).copy(), dtype=torch.long)
    j = torch.arange(M)[:,None]

    def run(u):
        layers = []
        for k, (a, b) in enumerate(zip(params[::2], params[1::2])):
            u = torch.bmm(u, a) + b
            if k < depth:
                u = torch.relu(u)
                layers.append(u)
        return u, layers

    optim = torch.optim.Adam(params, lr=.003, fused=True)
    f = g.raw.shape[1]
    rand = stream(g.name, seed, 3).uniform(-f**-.5, f**-.5, size=(f+1, width))
    initial = np.maximum(g.raw @ rand[:-1] + rand[-1], 0)
    for batch in ids:
        est, _ = run(x[batch])
        target = y[j,batch]
        loss = ((est-target).square()*denom[batch]).sum()/batch.shape[1]
        optim.zero_grad(set_to_none=True)
        loss.backward()
        optim.step()
    with torch.no_grad():
        q, layers = run(x.expand(M,-1,-1))
    q = q.numpy().transpose(1,2,0)[g.legal] * scale + avg
    if twin and np.array_equal(goal[:, ::2], -goal[:, 1::2]):
        np.testing.assert_allclose(q[:, ::2], -q[:, 1::2], atol=1e-6)
    return q, layers[0].numpy(), layers[-1].numpy(), initial


def pairs(g, ids):
    # Each seat receives equal mass, then uniform states, then an unordered pair.
    i, j = np.triu_indices(g.na, k=1)
    k, h = np.nonzero(g.legal[ids][:,i] & g.legal[ids][:,j])
    state = ids[k]
    left = g.row[state,i[h]]
    right = g.row[state,j[h]]
    w = g.weights(ids)[state] * 2/(g.num[state]*(g.num[state]-1))
    np.testing.assert_allclose(w.sum(), 1)
    return left, right, w


def votes(pred, pair):
    l, r, _ = pair
    # Uniform independent tie-breaking in expectation.
    return np.sign((pred[l]-pred[r]).round(11))


@dataclass
class Panel:
    name: str
    seed: int
    world: str = "control"
    width: int = 32
    steps: int = 400
    depth: int = 3
    twin: bool = False

    def __post_init__(self):
        g, r, u, z = game(self.name)
        self.g = g
        self.r = r
        self.pay = u[:, :len(BUYERS)]
        self.truth = dict(control=z, chance=u)[self.world]
        fit, reader_pool, self.market, self.test = split(g, self.seed)
        self.q, self.first, self.last, init = neural(
            g, self.seed, fit, self.truth, self.width, self.steps, self.depth, self.twin)
        self.views = [g.raw, init, np.empty((g.n,0)), *self.first]
        self.indices = [stream(self.name, self.seed, 2, i).permutation(reader_pool)
                        for i in range(len(BUYERS))]
        self.trades = [pairs(g, x) for x in (self.market, self.test)]

    def predictions(self, i, n, views=None):
        ids = self.indices[i][:n]
        assert len(ids) == n
        y = self.pay[:, i:i+1]
        g = self.g
        features = self.views if views is None else views
        return np.column_stack([predict(g, f, reader(g, f, ids, y))[:, 0] for f in features])

    def source_stats(self):
        l, r, w = self.trades[1]
        out = {}
        for k, val in (("learn", self.q), ("best", self.truth)):
            a = votes(val, (l,r,w))
            out[k] = w @ (a[:, ::2]*a[:, 1::2] == -1)
            out[k+"_ties"] = w @ (a[:, ::2]*a[:, 1::2] == 0)
            d = self.truth[l]-self.truth[r]
            out[k+"_gain"] = w @ (a*d/2)
        return out
