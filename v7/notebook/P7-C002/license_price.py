"""Exploratory price schedule for a renewal after identical validation trials."""
from pathlib import Path
import sys
import numpy as np

from retainer import COST
from school import save


def paired(d):
    rates=d['rates']
    n=int(d['size'])
    obs=d['observed']
    future=d['log'][:,:,0].mean(0,dtype=float)
    assert obs.shape==future.shape==(4,len(rates)*n*2)
    wish=obs[2:].max(0)-obs[:2].max(0)
    welfare=future[2:].max(0)-future[:2].max(0)
    actual=np.take_along_axis(future.reshape(2,2,-1),
        obs.reshape(2,2,-1).argmax(1,keepdims=True),axis=1)[:,0]
    assert np.array_equal(wish>COST,d['best']>=2)
    def other(u):
        # Mean across other buyers of same role within rate and assignment.
        t=u.reshape(len(rates),n//2,2,2)
        return ((t.sum(1,keepdims=True)-t)/(n//2-1)).reshape(-1,2)
    z=wish.reshape(-1,2)
    left,right=z.T
    freq=np.repeat(rates,n)
    noise=other(z*z)[:,1]-2*left*other(z)[:,1]+left**2
    for c in (0.,.0001,.0002,.0004,.0008,.0016,.0032,.0064):
        take=z>c
        both=take.all(1)
        cheap=wish>c
        ideal=welfare>c
        counter=np.where(cheap,actual[1]-c,actual[0])
        best=np.maximum(future[:2].max(0),future[2:].max(0)-c)
        for r in list(rates)+['both']:
            use=(freq==r) if r!='both' else np.full(len(freq),True)
            flat=use.repeat(2)
            values=wish[flat]
            quant=np.quantile(values,[.1,.25,.5,.75,.9])
            marginal=actual[1,flat]-c-actual[0,flat]
            mean=counter[flat].mean()
            wrong=(cheap!=ideal)[flat]
            opportunity=np.abs(welfare[flat]-c)
            yield dict(rate=r,price=c,pay=take[use].mean(),both=both[use].mean(),
                       both_null=(take[:,0]*other(take.astype(float))[:,1])[use].mean(),
                       neither=(~take[use]).all(1).mean(),
                       prob_ideal=ideal[flat].mean(),wrong=wrong.mean(),
                       objective_cost=(opportunity*wrong).mean(),
                       all_cost=best[flat].mean()-mean,selected=mean,
                       paid_gain=marginal[take[use].flatten()].sum()/len(marginal),
                       better=mean-max(actual[0,flat].mean(),actual[1,flat].mean()-c),
                       pair_rms=np.sqrt(((left-right)[use]**2).mean()),
                       null_rms=np.sqrt(noise[use].mean()),
                       median=quant[2],q25=quant[1],q75=quant[3],q10=quant[0],q90=quant[4])


if __name__=='__main__':
    root,out=map(Path,sys.argv[1:])
    def allrows():
        for h in [1,8]:
            with np.load(root/f'retainer_license_{h}.npz') as d:
                for row in paired(d):
                    yield dict(width=h,**row)
    save(out/'license_price.csv',allrows())
