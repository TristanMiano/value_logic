"""Prospective batch, see plan.md. Example: python panel.py run --blocks 0 20."""
import argparse
import csv
from dataclasses import replace
import copy
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t as student
import torch as t
from jobs import Case, Score, Sample, F, D, fit

HERE = Path(__file__).resolve().parent
BASE = 3102100
N = 32
CURRICULA = ('harbor', 'closed', 'both', 'stay')
MAIN = ('one','each','together')


def variants():
    for name in MAIN + ('star','bypass','pairs'):
        yield name, Case(name)
    for label, upd in (
        ('slim',dict(width=8)),('wide',dict(width=96)),('sat',dict(init='tanh')),
        ('memory',dict(replay=2)),('extra',dict(replay=-2)),
        ('rot',dict(rotate=True))):
        yield label, Case('each', **upd)
    for scale in ('share','unit'):
        yield scale, Case('together', scaling=scale)


def summarize(obs, pre):
    passed = ((pre['abs_retire'] <= .05) & (obs['min_teacher'] > .15)
              & (obs['regular'] <= .05))
    return dict(**{k:v.mean() for k,v in obs.items()},
                strict=passed.mean(), oldstrict=(passed & (obs['old'] <= .05)).mean(),
                never=(obs['guaranteed_max'] <= .15).mean(),
                coverage=(obs['retire'] > .15).mean(),
                started=(pre['abs_retire'] <= .05).mean(),
                preclose=(np.maximum(abs(pre['guaranteed_min']),
                                     abs(pre['guaranteed_max']))<=.05).mean(),
                spread=obs['retire'].std(ddof=1),
                switched=((np.maximum(abs(pre['guaranteed_min']),
                                      abs(pre['guaranteed_max']))<=.05)&passed).mean())


def cka(x,y):
    def gram(z):
        z = z.double()
        z = z - z.mean(dim=1,keepdim=True)
        return t.nn.functional.normalize(z.bmm(z.mT).flatten(1),dim=1)
    return (gram(x)*gram(y)).sum(1).mean().item()


def rerun(spec, seed, n, same):
    net, batch = Score(spec,seed+700000,n), Sample(spec,seed,n)
    if not same:
        batch.tasks = np.random.default_rng([seed+990000,213])
    for phase, count in [('pre',spec.pre),('normal',spec.steps)]:
        opt = net.optimizer()
        for i in range(count):
            net.fit(opt,*batch.learn(i,phase))
    return net


@t.no_grad()
def representation(net,other,b,seed):
    # 96 actual or counterfactual plans, same project labels, no test-based training.
    rng = np.random.default_rng([seed, 7832])
    p = rng.uniform(size=(b.n,96,1))
    x = (rng.uniform(size=(b.n,96,F)) < p).astype(np.float32)
    x[:,:,0] = rng.integers(0,2,size=(b.n,96))
    x[:,:,1+D:] = 0
    x = b.encode(t.tensor(x))
    v,h = net.value(x,True)
    w,g = other.value(x,True)
    def bids(z):
        raw = z.value(b.encode(b.pretest))
        j = len(b.j)
        return (raw[:,:j]-raw[:,[2*j+1]],raw[:,:j]-raw[:,j:2*j],
                raw[:,[2*j]]-raw[:,[2*j+1]])
    # Disagreement on a common uniform fee in [0,1].
    def disagree(u,v):
        return (u.clamp(0,1)-v.clamp(0,1)).abs().mean().item()
    d = [disagree(r,s) for r,s in zip(bids(net),bids(other))]
    return dict(first=cka(h[0],g[0]),last=cka(h[1],g[1]),
                regular=d[0],guarantee=d[1],retire=d[2],
                rmse_panel=(((v-w)**2).mean()**.5).item())


def block(seed, n, include_all=True):
    data, alignment = {}, {}
    for label, s in variants():
        net,b,h = fit(s,seed,n)
        for when, v in h.items():
            data[label,when] = summarize(v,h['pre'])
        if label in MAIN and include_all:
            for same in (True,False):
                other = rerun(s,seed,n,same)
                alignment[label,'same' if same else 'resample'] = representation(net,other,b,seed)
        if label not in ('each','slim','wide','one','together','sat','share','memory'):
            continue
        for cur in CURRICULA:
            bc = copy.deepcopy(b)
            test = copy.deepcopy(net)
            opt = test.optimizer()
            for u in range(s.post):
                test.fit(opt, *bc.learn(u,cur))
                if u+1 == 8:
                    data[label,cur+'8'] = summarize(test.read(bc),h['pre'])
            data[label,cur] = summarize(test.read(bc),h['pre'])
    assert all(np.isfinite(v) for row in data.values() for v in row.values())
    return data, alignment


def tests(data):
    def normal(name, k='retire'):
        return data[name,'normal'][k]
    a = normal('each')
    b = normal('one')
    return [
        ('each-one',a-b,.10),
        ('one-together',b-normal('together'),.12),
        ('share-each',normal('share')-a,.07),
        ('negative mean working error',-np.mean([normal(k,'regular') for k in MAIN]),-.02),
        ('extra-memory',normal('extra')-normal('memory'),.25),
        ('harbor-closed',data['each','harbor']['retire']-data['each','closed']['retire'],.20),
        ('negative guarantee error',-data['each','harbor']['guarantee_err'],-.04),
        ('narrow-standard closed',data['slim','closed']['guarantee']-data['each','closed']['guarantee'],.07),
        ('tanh-relu strict',normal('sat','strict')-normal('each','strict'),.30),
        ('tanh old penalty',normal('sat','strict')-normal('sat','oldstrict'),.50)
    ]


def write(p,rows):
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('w',newline='',encoding='utf8') as f:
        out = csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        out.writeheader()
        for r in rows:
            out.writerow({k:format(x,'.8g') if isinstance(x,(float,np.floating)) else x
                          for k,x in r.items()})


def save(parts, root):
    n = len(parts)
    alltests = [tests(d) for d,q in parts]
    mult = student.ppf(1-.025/len(alltests[0]),n-1)
    test_rows = []
    for col in zip(*alltests):
        m = np.array([v for _,v,_ in col])
        d = m.std(ddof=1)*mult/np.sqrt(n)
        name,_,bound = col[0]
        test_rows.append(dict(test=name,mean=m.mean(),lower=m.mean()-d,upper=m.mean()+d,
                              threshold=bound,pass_lower=int(m.mean()-d>bound)))
    write(root/'contrasts.csv',test_rows)
    for i,p in enumerate(['prices','representations']):
        rows = []
        for (label,phase),r in parts[0][i].items():
            rows.append(dict(case=label,stage=phase,
                             **{k:np.mean([part[i][label,phase][k] for part in parts]) for k in r}))
        write(root/f'{p}.csv',rows)
    write(root/'paired.csv', [dict(block=i,**{k:v for k,v,_ in tset}) for i,tset in enumerate(alltests)])
    print('passed',sum(x['pass_lower'] for x in test_rows), '/',len(test_rows))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=['run','assemble','dev'])
    p.add_argument('--blocks',nargs=2,type=int,default=[0,20])
    p.add_argument('--dir',type=Path)
    a = p.parse_args()
    if a.action=='dev':
        print(tests(block(303,4,True)[0]))
        sys.exit()
    if a.dir is None:
        p.error('specify --dir scratch path')
    if a.action=='run':
        import json
        a.dir.mkdir(exist_ok=True,parents=True)
        for i in range(*a.blocks):
            sample = block(BASE+i,N)
            vals = [[[l,s,{k:float(v) for k,v in row.items()}] for (l,s),row in q.items()] for q in sample]
            (a.dir/f'block{i}.json').write_text(json.dumps(vals),encoding='utf8')
            print(i,flush=True)
    if a.action=='assemble':
        import json
        parts = [[{(l,s):r for l,s,r in item} for item in json.loads((a.dir/f'block{i}.json').read_text())]
                 for i in range(20)]
        assert len(set(str(q) for q in parts))==20
        save(parts,HERE/'tables')
