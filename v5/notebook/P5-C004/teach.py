"""Fresh comparisons of planned levels on actual held-out student play."""
from argparse import ArgumentParser
from pathlib import Path
from time import perf_counter
from teach_setup import (GAMES, BLOCKS, VAR, BASE, R, Curriculum, opponent,
                         Game, Exam, EXAM, argbest)
from models import fresh
from prizes import students
import torch
import numpy as np

METHODS = ('rank3','deep_first','deep_last','shallow')
SCENARIOS = ('uniform', 'changed')


def forward(x, theta, actions):
    first = None
    for j in range(0, len(theta), 2):
        z = torch.bmm(x, theta[j])+theta[j+1]
        if j == len(theta)-2:
            dif = z[:, :, :actions]
            dif = dif - dif.mean(dim=-1, keepdim=True)
            return first, x, torch.cat((dif, z[:, :, actions:]), dim=-1)
        x = torch.relu(z)
        if j == 0:
            first = x


def nn(c, depth=4, steps=640, width=64, cap=10, batch=128, variants=None):
    """Center the common action prediction. Optimize summed squared loss.
    Reverse all output orientations, including the auxiliary labels, in pairs.
    """
    g = c.g
    variants = list(range(len(VAR))) if variants is None else list(variants)
    layer_dims = [g.raw.shape[1]]+[width]*depth+[g.na+R]
    init = fresh(layer_dims, c.block)
    raw = torch.tensor(g.raw, dtype=torch.float32)
    rows = np.random.default_rng([73103, c.block]).choice(c.fit, (steps,batch))
    for begin in range(0,len(variants),cap):
        choices = variants[begin:begin+cap]
        size = 2*len(choices)
        orientation = np.tile([1.,-1.],len(choices))
        label = np.repeat(c.labels[choices], 2, axis=0) * (
            orientation[:,None,None]/c.normalizer)
        y = torch.tensor(np.ascontiguousarray(label.transpose(1,0,2)),dtype=torch.float32)
        param = [torch.nn.Parameter(torch.from_numpy(t).repeat(size,1,1))
                 for layer in init for t in [layer[:-1],layer[-1:]]]
        opt = torch.optim.Adam(param,lr=.002,fused=True)
        for idx in torch.tensor(rows,dtype=torch.int64):
            _, _, out = forward(raw[idx].expand(size,-1,-1),param,g.na)
            loss = ((out-y[idx].transpose(0,1))**2).sum()/batch
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
        with torch.no_grad():
            F,L,Y = forward(raw.expand(size,-1,-1),param,g.na)
            Z = Y.numpy().astype(float)*orientation[:,None,None]*c.normalizer
            assert np.isfinite(Z).all()
            for j in range(size):
                v = choices[j//2]
                pred = Z[j,:,:g.na]+c.intercept
                zloss = ((Z[j,c.test,g.na:]-c.z[v,c.test])**2).sum(1).mean()
                h = [F[j].numpy().astype(float)]
                if depth > 1:
                    h += [L[j].numpy().astype(float)]
                yield v, j%2, h, pred, zloss


def old_skill(c, q):
    g = c.g
    lost = ((q[c.test]-c.action[c.test])**2).mean()
    policy = argbest(q[g.legal][:,None], g.offset)
    original = g.evaluate(c.old[:, :1],policy,c.test)[0]
    return float(original), float(lost)


def exact_compare(g, block):
    # Auction and board symmetry groups can induce ties. There is no
    # weighting or deletion based on the exam answer.
    changed, _ = opponent(g)
    prize = students(g, block, 8)
    a = Exam(g, block, rewards=prize)
    b = Exam(changed, block, rewards=prize)
    assert np.array_equal(a.train,b.train) and np.array_equal(a.test,b.test)
    return [a,b]


def metrics(exams, h):
    rows = []
    for e in exams:
        cash, regret, mse = e.run(h)
        data = np.stack([cash-e.random, regret, mse, e.best-e.random], axis=1)
        rows.append(data.reshape(len(EXAM),-1,4).mean(1))
    # Use the original, fully uniform factual forecast for both.
    return np.stack(rows), exams[0].forecast(h)[1]


def run(g, b, dest, steps=640):
    started = perf_counter()
    c = Curriculum(g,b)
    exams = exact_compare(g, b)
    raw, factual = [], []
    for h in [*c.base,c.target,c.dictionary]:
        m,f = metrics(exams,h)
        raw.append(m)
        factual.append(f)
    sizes = (len(METHODS),len(VAR),2)
    old = np.full((*sizes,3),np.nan)
    score = np.full((*sizes,len(exams),len(EXAM),4),np.nan)
    ahead = np.full(sizes,np.nan)
    for j in range(len(VAR)):
        h, q = c.low(j)
        m,f = metrics(exams,h)
        score[0,j] = m
        ahead[0,j] = f
        z = c.A@c.P[j]@c.P[j].T@(c.A[c.fit].T@c.z[j,c.fit])
        zloss = np.mean(((z[c.test]-c.z[j,c.test])**2).sum(1))
        old[0,j] = [*old_skill(c,q), zloss]
    for dep, first in [(4,1),(1,3)]:
        for v, orientation, hs, q, zloss in nn(c, depth=dep, steps=steps):
            skill = old_skill(c,q)
            for j,h in enumerate(hs):
                m,f = metrics(exams,h)
                key = (first+j, v, orientation)
                score[key] = m
                ahead[key] = f
                old[key] = [*skill,zloss]
    assert np.isfinite(score).all() and np.isfinite(old).all() and np.isfinite(ahead).all()
    assert min(c.margins)>1e-9
    # No training on downstream rewards. All records exclude initial test states.
    np.savez_compressed(dest, game=g.name, block=b, methods=METHODS, variants=VAR,
                        direct=BASE, exams=EXAM, situations=SCENARIOS, steps=steps,
                        pre=c.pre, gaps=c.margins, reward=score, fitted=ahead, skill=old,
                        baselines=raw, baseforecast=factual, energy=c.energy,
                        normalizer=c.normalizer)
    print(g.name, b, f'{perf_counter()-started:.2f}s', flush=True)


if __name__ == '__main__':
    p = ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('blocks',nargs='*',type=int)
    p.add_argument('--games',nargs='+',default=GAMES,choices=GAMES)
    p.add_argument('--steps',type=int,default=640)
    a = p.parse_args()
    a.work.mkdir(exist_ok=True,parents=True)
    for name in a.games:
        g=Game(name)
        for b in (a.blocks or BLOCKS):
            run(g,b,a.work/f'teacher_{name}_{b}_{a.steps}.npz',a.steps)
