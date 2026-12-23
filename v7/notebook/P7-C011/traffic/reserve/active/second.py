"""One additional old answer. The earlier offices supply the empirical conversion tables."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from evaluation import questions, BLOCKS, KEY, ROSTER, HERE
from check import test_menus
from reader import sign, ask
from copies import intervals
from more import interview
from newtown import STARTING, FURTHER


def fixed(w,e):
    q = .5-.2*e
    return int(ask(w,.065,.67,q)>ask(w,.065,.74,1-q))


def responses(old):
    # Same price policy as more.py, substituting mean coefficients of q8.
    w = old.reshape(-1,52)
    z = questions(old)['q8'].reshape(-1,5)
    e = np.array([sign(i) for i in w])
    b = np.array([fixed(i,s) for i,s in zip(w,e)])
    c = np.array([interview(i,l,l/r,s)==1. for i,l,r,s in zip(w,z[:,1],z[:,2],e)],dtype=int)
    return z,e,b,c


def trust(old):
    # Fit mean signed strength for each reported sign and estimated strength
    # using all and only the previous, 131201-series histories.
    z,e,b,c = responses(old)
    truth = np.repeat([s*m for _,_,s,m in FURTHER],old.shape[1])
    out = []
    for name,y in [('fixed',b),('paid',c)]:
        code = 2*(e>0)+y
        table = np.bincount(code,weights=truth)/np.bincount(code)
        assert len(table)==4 and np.isfinite(table).all()
        print(name,'pilot',table,'strength accuracy',np.mean(y==(abs(truth)==1)))
        out.append(table)
    return out


def score(old,links,roster,start):
    z,e,b,c = responses(old)
    x,target,advice = test_menus(old,roster,start)
    s = np.repeat(np.array(roster),old.shape[1],axis=0)
    w = old.reshape(-1,52)
    true_price = np.array([interview(v,l,t,h)==1. for v,(l,t,h,a) in zip(w,s)])
    true_fixed = np.array([fixed(v,h) for v,(_,_,h,a) in zip(w,s)])
    data = dict(key=np.tile(np.arange(old.shape[1])+start,len(roster)),strength=s[:,3],
                expected=s[:,2],known_fixed=true_fixed==(s[:,3]==1),
                known_price=true_price==(s[:,3]==1))
    estimates = {'avg':.6*e}
    for label,val,link in zip(['fixed','paid'],[b,c],links):
        data[label] = val==(s[:,3]==1)
        estimates[label] = e*(.2+.8*val)
        estimates[label+'_soft'] = link[2*(e>0)+val]
    for name,m in estimates.items():
        u = z.copy()
        u[:,4] = u[:,2]*m
        val = np.einsum('kmd,wkd->wkm',x,u.reshape(len(roster),-1,5))
        data[name+'_loss'] = 1.e6*(np.maximum(target,0.)-(val>0)*target).mean(axis=2).ravel()
        data[name+'_hit'] = ((val>0)==(target>0)).mean(axis=2).ravel()
    d = pd.DataFrame(data)
    d['batch'] = (d.key-start)//4
    return d


def tests(d):
    h = d.groupby('batch').mean()
    assert len(h)==BLOCKS
    return intervals([
        ('fixed',h.fixed,.62),
        ('paid',h.paid,.68),
        ('later',h.paid-h.fixed,.015),
        ('trust',h.fixed_loss-h.fixed_soft_loss,0.),
        ('hedge',h.avg_loss-h.fixed_loss,0.),
        ('price',h.avg_loss-h.paid_loss,2.),
        ('benefit',h.avg_loss-h.fixed_soft_loss,0.),
    ])


if __name__=='__main__':
    prior = np.load(HERE/'tables'/'new.npz')['g'].astype(float)
    links = trust(prior)
    if sys.argv[1]=='pilot':
        d = score(prior,links,FURTHER,STARTING)
        print(d.groupby('strength').mean().round(5).to_string())
    else:
        old = np.load(Path(sys.argv[1])/'offices.npz')['g'].astype(float)
        d = score(old,links,ROSTER,KEY)
        check = tests(d)
        print(check.round(6).to_string(index=False))
        for tag,frame in [('questions',d.groupby(['strength','batch']).mean().reset_index()),
                          ('averages',d.groupby('strength').mean().reset_index()),
                          ('forecasts',check)]:
            frame.to_csv(Path(sys.argv[1])/(tag+'.csv'),index=False,float_format='%.10g',lineterminator='\n')
