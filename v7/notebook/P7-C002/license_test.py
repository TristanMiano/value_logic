"""Compare one personalized validation choice against immediate commitment."""
from pathlib import Path
import sys
import numpy as np

from licenses import RATES, PAIRS, HORIZON, COMPARE
from retainer import OPTIONS, COST
from school import save


def matched(work,h):
    with np.load(work/f'retainer_license_{h}.npz') as d:
        log=d['log']
        selected=d['best']
        direct=d['direct']
        trial=d['judge'][0]-COST/2
        assert np.array_equal(d['rates'],RATES)
    move=np.load(work/f'reverse_{h}.npz')['path']
    assert len(log)==len(move)==HORIZON
    assert len(direct)==HORIZON+COMPARE
    ix=np.arange(len(selected))
    f=np.array([0.,0.,COST,COST])[:,None]
    expense=f[selected,0]
    x=move[:,:,0].mean(axis=0,dtype=float)-expense
    for k in (128,512,1024,HORIZON):
        raw=log[:k,:,0].mean(axis=0,dtype=float)
        rates=raw-f
        own=rates[selected,ix]
        pay=(trial*COMPARE+own*k)/(COMPARE+k)
        peer=rates[selected[ix^1],ix]
        nxt=direct[:COMPARE+k,:,0].mean(axis=0,dtype=float)-f
        vals=dict(trial=trial,own=own,peer=peer,swap=own-peer,
                  agree=(selected>=2)==(selected[ix^1]>=2),
                  selected=pay,paid=selected>=2,
                  buy_fraction=(log[:k,:,2]<2)[:,selected,ix].mean(0))
        if k==HORIZON:
            vals.update(literal=x[0],flipped=x[1],gap=x[1]-own,
                        repair=x[1]-x[0],decline_literal=(move[:,0,2]==2).mean(0),
                        decline_flipped=(move[:,1,2]==2).mean(0))
        for j,label in enumerate(OPTIONS):
            vals[label]=nxt[j]
        yield k,{s:a.reshape(len(RATES),PAIRS,2).mean(-1) for s,a in vals.items()}


def compute(work):
    # Paired bootstrap reselects the best fixed method on each resample.
    rng=np.random.default_rng(72024)
    b=4096
    count=np.zeros((b+1,len(RATES),PAIRS))
    count[0]=1.
    for i in range(2):
        n=PAIRS//2
        count[1:,:,i::2]=rng.multinomial(n,np.full(n,1/n),size=(b,len(RATES)))
    count/=len(RATES)*PAIRS
    by={}
    rows=[]
    for h in [1,8]:
        for k,s in matched(work,h):
            for i,rate in enumerate(RATES+['both']):
                a=count if rate=='both' else count[:,i:i+1]*len(RATES)
                m={t:np.einsum('bri,ri->b',a,x if rate=='both' else x[i:i+1])
                   for t,x in s.items()}
                fixed=np.maximum.reduce([m[t] for t in OPTIONS])
                m.update(fixed=fixed,advantage=m['selected']-fixed)
                if rate=='both':
                    by[h,k]=m
                rows.append(dict(width=h,rate=rate,blocks=k,
                                 **{t:x[0] for t,x in m.items()},
                                 se=m['advantage'][1:].std(ddof=1)))
    return rows,by


def tests(by):
    def one(g,label,d,t,op,scale=1.e6):
        x=d*scale
        y=x[0]
        ok={'gt':y>t,'lt':y<t,'abslt':abs(y)<t}
        q=np.quantile(x[1:],[.025,.975])
        return dict(test=g,name=label,mean=y,margin=t,op=op,met=int(ok[op]),
                    se=x[1:].std(ddof=1),low=q[0],high=q[1])
    v=by[8,HORIZON]
    u=by[1,HORIZON]
    s=by[8,512]['advantage']
    yield one(1,'short',s,100,'lt')
    yield one(1,'long',v['advantage'],75,'gt')
    yield one(1,'change',v['advantage']-s,65,'gt')
    yield one(2,'personal',v['swap'],200,'gt')
    yield one(2,'agreement',v['agree'],.6,'lt',1.)
    for h,d in [(1,u),(8,v)]:
        yield one(3,'literal'+str(h),d['literal'],-8000,'lt')
        yield one(3,'repair_gap'+str(h),d['gap'],1200,'abslt')
    yield one(4,'width',v['advantage']-u['advantage'],0,'gt')
    yield one(4,'small',u['swap'],100,'gt')


if __name__=="__main__":
    root,out=map(Path,sys.argv[1:])
    rows,by=compute(root)
    for row in rows:
        for key in rows[-1]:
            row.setdefault(key,"")
    save(out/'license.csv',rows)
    save(out/'license_test.csv',tests(by))
