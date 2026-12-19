"""Recalculate inferential summaries from the saved rows alone.
Also recalculate supporting prices by LP rather than cross products and
verify receipt and lesson comparisons. No trained models needed.
"""
from pathlib import Path
from math import fsum,sqrt
from statistics import stdev
import csv
from scipy.stats import t,beta
from scipy.optimize import linprog
import numpy as np

ROOT=Path(__file__).resolve().parent/'tables'


def data(p):
    with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))


def check(x,y,eps=1.e-7):
    assert abs(x-y)<eps*(1+abs(y)),(x,y)


def intervals():
    families=rows=0
    for p in sorted(ROOT.glob('*_units.csv')):
        if p.stem=='offers_units':continue  # differently grouped school panels
        frame=data(p)
        q=p.with_name(p.stem[:-6]+'.csv')
        tests=data(q)
        families+=1
        n=len(frame)
        assert len(set(x['index'] for x in frame))==n
        tail=.025/len(tests)
        cutoff=t.ppf(1.-tail,n-1)
        for r in tests:
            assert n==int(r['n'])
            x=[float(m[r['test']]) for m in frame]
            mean=fsum(x)/n
            if r['method']=='paired':
                half=cutoff*stdev(x)/sqrt(n)
                low,high=mean-half,mean+half
            else:
                assert r['method']=='binomial' and set(x)<={0.,1.}
                k=sum(x)
                low=0 if not k else beta.ppf(tail,k,n+1-k)
                high=1 if k==n else beta.ppf(1.-tail,k+1,n-k)
            for a,b in zip((low,mean,high),('lower','mean','upper')):
                check(a,float(r[b]))
            target=float(r['target'])
            verdict=low>target if r['direction']=='>' else high<target
            assert int(verdict)==int(r['cleared']),(q,r,low,high)
            rows+=1
    print('Rebuilt means, intervals and margin decisions',families,rows)


def hull():
    cases=[
        ('steep',[24,64,65],[[0,0,1],[.15,.85,0],[.89,.11,0]],.006),
        ('gentle',[20,24,65],[[1,0,0],[0,.45,.55],[.69,.31,0]],.0004)]
    panels=data(ROOT/'unrestricted_samples.csv')
    score=data(ROOT/'unrestricted_gains.csv')
    for name,indices,plan,fee in cases:
        for size in (8,12):
            def match(r):
                return r['case']==name and int(r['size'])==size
            x=sorted(filter(match,score),key=lambda r:int(r['school']))
            assert [int(r['school']) for r in x]==list(range(72))
            y=np.array([[float(r[f'slot{j}']) for j in range(3)] for r in x])
            # Find supporting simplex weights by equalities on three schools.
            support=np.linalg.solve([y[k]-y[indices[0]] for k in indices[1:]]+[[1.,1.,1.]],[0,0,1])
            assert min(support)>0
            price=y@support
            margin=price[indices[0]]-np.delete(price,indices).max()
            assert margin>0
            payments=plan@y[indices]
            # Try replacing each allocation by ANY mixture that weakly
            # improves every constituent while increasing the total.
            for proposed in payments:
                alt=linprog(-y.sum(1),A_ub=-y.T,b_ub=-proposed,A_eq=np.ones((1,72)),b_eq=[1.])
                assert alt.success
                check(-alt.fun,proposed.sum())
            moves=np.diff(np.vstack([payments[-1],payments]),axis=0)
            panel=np.array([[float(r[f'step{i}_slot{j}']) for i in range(3) for j in range(3)]
                            for r in panels if match(r)]).reshape(320,3,3)
            np.testing.assert_allclose(panel.mean(0),moves,rtol=0,atol=1.e-8)
            np.testing.assert_allclose(panel.sum(1),0.,rtol=0,atol=1.e-8)
            assert ((moves>fee).sum(1)==2).all()
            yes=((panel>fee).sum(2)>=2).all(1)
            print(name,size,'gap',round(margin,6),'individual',int(yes.sum()),
                  'second change',moves[2].round(5))


def curriculum():
    # Separate float32 means and the 96-decision multiplier give
    # small differences. Check much more closely than the .001 reporting unit.
    def money(x,y):assert abs(x-y)<3.e-6,(x,y)
    for r in data(ROOT/'coach.csv'):
        net=.5*int(r['length'])*(.25*float(r['real'])-.15*float(r['absent']))-.15*float(r['spent'])
        money(net,float(r['net']))
    for r in data(ROOT/'receipt.csv'):
        buy=float(r['buy'])
        target=int(r['fixed'])
        money(abs(target-buy),float(r['wrong']))
        money((.4*target-.15)*buy,float(r['payout']))
        money(float(r['prior_net'])+24*float(r['payout']),float(r['next']))
    print('Validated revenue accounting for learning and later decisions.')


if __name__=='__main__':
    intervals()
    hull()
    curriculum()
