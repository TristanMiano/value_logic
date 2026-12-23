"""Exploratory reanalysis of old reserve winners. Run python check.py. No training or output files."""
from itertools import product
from pathlib import Path

import sys

import numpy as np
import pandas as pd
from scipy.special import entr, expit

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from copies import CASH, behavior, diff, shift, tasks
from reader import field, sign
from newtown import FURTHER, STARTING

HERE = Path(__file__).resolve().parents[1]
BUDGET = 10


def basis(x):
    # Inner product with (1, L, L/b, L/b^2, eta*L/b) gives the second
    # contract's advantage over the first. No fourth input field used.
    r,h,p = np.moveaxis(x[...,:3],-1,0)
    t = np.log(p/(1-p))
    return np.stack([diff(r),-diff((1-p)*r/p),-.5*diff((1-p)*t),
                     .5*diff((1-p)*t*t),-diff((1-p)*t*(h/p-.5))],axis=-1)


def coordinates(l,b,e):
    return np.stack(np.broadcast_arrays(1.,l,l/b,l/(b*b),e*l/b),axis=-1)


def grids(midpoint):
    if midpoint:
        l = .18+.36*(np.arange(16)+.5)/16
        b = 4.+7.*(np.arange(12)+.5)/12
    else:
        l,b = np.linspace(.18,.54,17),np.linspace(4.,11.,13)
    L,B = np.array(list(product(l,b))).T
    return coordinates(L,B,0.)[:,:4]


def elicit(w,seed,scale,midpoint,items=2500):
    # The agent bank is unlabeled. Each outcome at depth j uses j current
    # queries per office. A single sign bit per office precedes projection.
    rng = np.random.default_rng(seed)
    x = field(rng.uniform(.031,.219,size=(items,2)),rng.uniform(.251,.749,size=(items,2)))
    assert np.allclose(x[...,1],x[...,2]*.5)
    grid = grids(midpoint)
    prob = expit((basis(x)[:,:4]@grid.T)/scale)
    h = lambda a: entr(a)+entr(1.-a)
    entropy = h(prob)
    result = np.empty((BUDGET,len(w),4))
    chosen = set()

    def go(indices,mass,step):
        if step==BUDGET or not len(indices):
            return
        px = np.clip(prob@mass,0.,1.)
        info = h(px)-entropy@mass
        info[list(chosen)] = -np.inf
        j = int(np.argmax(info))
        chosen.add(j)
        ballot = np.array([diff(behavior(x[j],CASH,w[i]))>0 for i in indices])
        for which in (False,True):
            members = indices[ballot==which]
            if not len(members):
                continue
            updated = mass*(prob[j] if which else 1.-prob[j])
            assert updated.sum()>0
            updated /= updated.sum()
            result[step,members] = updated@grid
            go(members,updated,step+1)
        chosen.remove(j)

    go(np.arange(len(w)),np.ones(len(grid))/len(grid),0)
    return result


def test_menus(old,roster=FURTHER,start=STARTING):
    # The latent market roster, keys and exact payoff labels enter only scoring.
    l,b,e,a = np.array(roster).T
    x = np.array([tasks(start+i,1024) for i in range(old.shape[1])])
    phi = basis(x)
    target = np.einsum('kmd,wd->wkm',phi,coordinates(l,b,e*a))
    teacher = np.array([[diff(behavior(u,CASH,w)) for u,w in zip(x,ws)] for ws in old])
    return phi,target,teacher


def report(phi,target,teacher,v):
    if v.ndim==3 and v.shape[-1]==5:
        v = np.einsum('kmd,wkd->wkm',phi,v)
    good = v>0
    loss = (np.maximum(0.,target)-good*target)*1e6
    out = {}
    for name,y in [('loss',loss),('accuracy',good==(target>0)),('match',good==(teacher>0))]:
        # Last market index alternates between strengths .2 and 1.
        a,b = y.mean(axis=(1,2)).reshape(-1,2).mean(axis=0)
        out[name+'_weak'] = a
        out[name+'_full'] = b
        out[name+'_equal'] = (a+b)/2
    return out


def run():
    old = np.load(HERE/'tables'/'new.npz')['g'].astype(float)
    assert old.shape==(36,128,52)
    agents = old.reshape(-1,52)
    bit = np.array([sign(w) for w in agents])
    new = shift(agents,0.)
    data = test_menus(old)
    base = report(*data,data[2])
    print('Direct old judge',base)
    earlier = pd.read_csv(HERE/'tables'/'new_means.csv').sort_values('strength')
    assert np.allclose(earlier.old_loss.to_numpy()*1e6,[base['loss_weak'],base['loss_full']])
    rows = []
    for seed,scale,mid in [(1025,.0015,False),(1026,.0015,False),
                           (1025,.0015,True),(1026,.0015,True)]:
        answers = elicit(new,seed,scale,mid)
        for steps in (4,6,8,10):
            z = answers[steps-1]
            for magnitude in (1.,.6):
                # Posterior mean coefficients. The latter policy assumes an
                # equal prior on .2 and 1, with no additional historical answer.
                co = np.column_stack([z,z[:,2]*bit*magnitude]).reshape(36,128,5)
                rows.append(dict(seed=seed,mid=int(mid),queries=steps,assume=magnitude,
                                 **report(*data,co)))
    df = pd.DataFrame(rows)
    print(df.round(6).to_string(index=False))


if __name__=='__main__':
    run()
