"""Reweight neural instruction without mentioning the job. Run teach.py DEST."""
from pathlib import Path
import argparse

import numpy as np
import pandas as pd
import torch
from scipy.stats import t
from torch.nn.functional import binary_cross_entropy_with_logits

from ears import LOUD, SEED, world, encode, decode
from terms import career

STYLES = ['low', 'equal', 'high']
SIZES = [2, 3, 48]
MARKETS = [("down", [.2, 32]), ("up", [32, .2])]


def cka(x, y):
    u, v = [z-z.mean(1, keepdims=True) for z in [x,y]]
    def product(a, b):
        return np.sum((a.transpose(0,2,1) @ b)**2, axis=(1,2))
    den = np.sqrt(product(u,u)*product(v,v))
    return np.divide(product(u,v), den, out=np.full_like(den,np.nan), where=den > 0.)


def batch(keys, width):
    inputs, ix = zip(*(world(i) for i in keys))
    order = np.concatenate(ix)
    y = torch.tensor(LOUD[order[:,:512]], dtype=torch.float64)
    x = torch.tensor(np.repeat(np.stack(inputs), 2, axis=0))
    examples = x[torch.arange(len(order))[:,None], torch.tensor(order[:,:512])]
    rows = []
    for key in keys:
        for side in range(2):
            rng = np.random.default_rng([SEED, 2*key+side, width, 1])
            rows.append([rng.normal(size=(10,width))*np.sqrt(.2),
                         rng.normal(size=(1,width))*.05,
                         rng.normal(size=(width,1))/np.sqrt(width), np.zeros((1,1))])
    for name, pair in zip(STYLES, [(2.,1.), (1.5,1.5), (1.,2.)]):
        factor = (pair[0]+(pair[1]-pair[0])*y)/1.5
        params = [torch.tensor(np.stack(col), requires_grad=True) for col in zip(*rows)]
        w, b, v, c = params
        opt = torch.optim.Adam(params, lr=.025, foreach=False)
        for _ in range(192):
            opt.zero_grad(set_to_none=True)
            pred = (torch.relu(examples.bmm(w)+b).bmm(v)+c).squeeze(-1)
            err = binary_cross_entropy_with_logits(pred,y,reduction='none')
            (err*factor).mean(1).sum().backward()
            opt.step()
        with torch.no_grad():
            layer = torch.relu(x.bmm(w)+b)
            bits = ((layer.bmm(v)+c).squeeze(-1)>=0).numpy()
            h = layer.numpy()
            similarity = cka(h[::2], h[1::2])
            other = cka(h[::2], np.roll(h[1::2], 1, axis=0))
        for k, (idx,p) in enumerate(zip(order,bits)):
            yield dict(district=keys[k//2], side=k%2, width=width, teacher=name,
                       hit=(p[idx[512:]]==LOUD[idx[512:]]).mean(),
                       dark=p[~LOUD].mean(), light=p[LOUD].mean(),
                       cka=similarity[k//2], rotated=other[k//2],
                       agree=(p==bits[k^1]).mean(), signal=encode(p))


def train():
    for w in SIZES:
        for i in range(25000,25256,32):
            yield from batch(range(i,i+32), w)
        print(w,'done',flush=True)


def analyze(df, dest):
    assert len(df) == 256*2*3*3
    channels = df[['dark','light']].to_numpy()
    bits = np.stack([decode(s) for s in df.signal])
    assert np.array_equal(channels,np.stack([bits[:,~LOUD].mean(1),bits[:,LOUD].mean(1)],1))
    for name, prices in MARKETS:
        _,g,l,_,_ = career(channels,np.array(prices))
        df['value_'+name] = -l
        df['gap_'+name] = g[:,0]
    df.to_csv(dest/'teachers.csv',index=False,lineterminator='\n')
    summary = df.groupby(['width','teacher']).mean(numeric_only=True).drop(columns=['side','district'])
    summary['cka_n'] = df.groupby(['width','teacher']).cka.count()//2
    summary.to_csv(dest/'means.csv',lineterminator='\n')
    print(summary.round(6).to_string())

    trials = []
    def test(label,y,threshold,tol=None):
        assert len(y)==256 and np.isfinite(y).all()
        m = np.mean(y)
        span = t.isf(.025/8,255)*np.std(y,ddof=1)/16 if np.ptp(y.astype(float))>0 else 0.
        ok = abs(m)+span < tol if tol else m-span > threshold
        trials.append(dict(name=label,mean=m,lo=m-span,hi=m+span,
                           threshold=threshold,tolerance=tol,passed=int(ok)))

    purchases = []
    for w in SIZES:
        tab = df[df.width==w].set_index(['district','side','teacher']).sort_index()
        def score(metric,label):
            return tab.xs(label,level='teacher')[metric].to_numpy().reshape(256,2)
        effects = []
        for market, (chosen, rival, sign) in enumerate([('high','low',1.), ('low','high',-1.)]):
            key = MARKETS[market][0]
            v = 'value_'+key
            g = 'gap_'+key
            delta = score(v,chosen)-score(v,rival)
            change = score(g,chosen)-score(g,rival)
            both = (delta>.00002).all(1)
            effects.append(np.abs(delta).mean(1))
            if w==2:
                test('value '+key,delta.mean(1),.00003)
                test('pay '+key,both,.30)
                test('gap '+key,sign*change.mean(1),.03 if sign>0 else .02)
            purchases.append(dict(width=w,cheap=key,pay=both.mean(),other=(delta<-.00002).all(1).mean(),
                        solo=(delta>.00002).mean(),value=delta.mean(),gap=change.mean(),
                        over_equal=(score(v,chosen)-score(v,'equal')).mean(),
                        both_over_equal=((score(v,chosen)-score(v,'equal'))>.00002).all(1).mean()))
        if w==2:
            test('accuracy',(score('hit','high')-score('hit','low')).mean(1),None,.02)
        if w==48:
            test('wide',np.mean(effects,axis=0),None,.00001)
    for name,rows in [('purchases',purchases),('margins',trials)]:
        frame = pd.DataFrame(rows)
        frame.to_csv(dest/(name+'.csv'),index=False,lineterminator='\n')
        print(frame.to_string(index=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("dest", type=Path)
    parser.add_argument("--threads", type=int, default=6)
    args = parser.parse_args()
    args.dest.mkdir(exist_ok=True, parents=True)
    torch.set_num_threads(args.threads)
    torch.use_deterministic_algorithms(True)
    analyze(pd.DataFrame(train()),args.dest)
