"""Extended training. Fused row and column sums avoid panels of quadratic size."""
import sys
import time
from pathlib import Path
import torch
import numpy as np

from evidence import child, table
from exchangeable import path, law

DEVICE = 'cuda'


def panel(seed, tag, k, m, n):
    rng = np.random.default_rng(child(seed, 934, tag))
    xy = torch.tensor(rng.integers(2, size=(k,m+n),dtype='i1'),
                      dtype=torch.float32, device=DEVICE)
    return xy[:,:m].contiguous(), xy[:,m:].contiguous()


def posterior(data, code, t):
    a,b = data
    w = code[:,None]
    one = (a*w).T @ b
    all_pairs = a.T @ b
    first = (w*b).sum(0)
    all_b = b.sum(0)
    count = code.sum()
    val = []
    for s in [-t,t]:
        den = (.5 - .5*s) * count + s*first
        total = (.5 - .5*s)*len(w)+s*all_b
        def estimate(amt,k):
            p = (.5+.5*s)*amt/k.clamp(min=.0001)
            return torch.where(k>0,p,.25+.25*s)
        val.append([estimate(all_pairs-one,total-den), estimate(one,den)])
    return val


def classify(data, book, t):
    a,b = data
    bias = 0.
    vec = 0.
    rate = 0.
    for (lo,hi),s in zip(book,[-t,t]):
        rate = rate + (1+s)*(hi-lo)
        d = (lo.square()-hi.square()).sum(0)
        bias = bias + (.5-.5*s)*d.sum()
        vec = vec + s*d
    return (((a @ rate)*b).sum(1) + b @ vec + bias > 0).float()


def test(fresh, students, book, t, n):
    code = classify(fresh, book, t)
    decoder = posterior(students, classify(students, book, t), t)
    a,b = fresh
    gain = 0.
    for z in [0, 1]:
        mask = (code==z).float()
        pair = (a*mask[:,None]).T @ b / len(code)
        single = (b*mask[:,None]).mean(0)
        for decision,s in zip(decoder,[-t,t]):
            mu = decision[z]
            r = .25+.25*s
            diff = ((r*r-mu.square())*((.5-.5*s)*mask.mean()+s*single)
                    + (1+s)*(mu-r)*pair)
            gain = gain+diff.sum()*16/n
    def how(x):
        return (code==x).float().mean().item()
    return dict(gain=gain.item(), job=how(a[:,0]*b[:,0]), fact=how(a[:,0]),
                value=how(b[:,0]), mix=how((a.mean(1)+b.mean(1)>1).float()),
                best=.5+.5*((2*code-1)@(2*a-1)/len(code)).abs().max().item())


def track(data, fresh, students, t, checkpoints, kind='task', start=None, warm=0):
    a,b = data
    if not warm:
        if kind == 'task':
            code = a[:,0]*b[:,0]
        elif kind == 'fact':
            code = a[:,0]
        else:
            code = start
    else:
        code = classify(data, start, t)
    done = False
    result = {}
    for k in range(warm+1, max(checkpoints)+1):
        if not done:
            book = posterior(data, code, t)
            nxt = classify(data, book, t)
            movement = (code != nxt).float().mean().item()
            done = movement == 0
            code = nxt
        if k in checkpoints:
            output = test(fresh, students, book, t, b.size(1))
            result[k] = dict(**output, move=movement)
    return result, book


def audit():
    from bureau import centers, payoff, encode
    for m,n in [(3,8),(33,21),(64,64)]:
        for t in [0.,.6,1.]:
            data = panel(15,33,3349,m,n)
            b = panel(15,34,1079,m,n)
            c = panel(15,35,1061,m,n)
            def expanded(env):
                a,g = (x[None] for x in env)
                return a, g, (a[...,None]*g[:,:,None,:]).flatten(2)
            reg = data[0][:,0]*data[1][:,0]
            rule = posterior(data,reg,t)
            tr = expanded(data)
            ev = expanded(b)
            df = expanded(c)
            original = centers(*tr[1:],reg[None,:,None],t)
            old = encode(ev,original,t)
            new = classify(b,rule,t)
            assert (old.flatten()==new).all()
            rec = encode(df,original,t)
            sup = centers(*df[1:],rec,t)
            lo,hi = payoff(ev,sup,t)
            score = (lo+old*(hi-lo)).mean().item()
            assert abs(score-test(b,c,rule,t,n)['gain']) < 5e-5
    print('Alternative implementation matches on nine panel/notice checks')


def config():
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.set_num_threads(1)


if __name__ == '__main__':
    config()
    audit()
