"""Measure the force of the last correction. Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
from itertools import product
import numpy as np
from measure import table,interval
from report_stats import pair

N=128
B=np.tile([1,-1],N)
R=np.arange(2*N)
# Rows in the publisher's own coordinates throughout. i truths which
# favor and j truths which disfavor the publisher answered correctly.
NAMES=['perfect','per','share','contrary']


def offer(a,m,d):
    if a=='perfect':
        return .01*(d==1.)
    if a=='per':
        return .01*(d-m+1.)*.5
    if a=='share':
        return .01*(d+1.)*.5
    if a=='contrary':
        return .01*(1-m)
    raise ValueError(a)


def school(y,style,surcharge=0.,k=5):
    # y has shape (n,(k+1)^2,2), in the owner's convention.
    types=np.array(list(product(range(k+1),repeat=2)))
    m=(types[:,0]-types[:,1])/k
    d=(types[:,0]+types[:,1])/k-1.
    own=k*(k+1)
    fees=offer(style,m,d)
    assert abs(fees[-1]-.01)<1.e-12
    if style in ('perfect','per'):
        assert abs(fees[own])<1.e-12
    u=y[:,:,0]-surcharge*m
    v=y[:,:,1]
    w=u-fees
    best=np.argmax(w,axis=1)
    lead=u[:,-1]-np.max(u[:,:-1],axis=1)
    choose=w[:,-1]>w[:,:-1].max(1)
    conf=abs(v[:,-1]-v[:,own]+.20)<.025
    joint=choose&conf
    s=u[:,-1]-u[:,0]
    p=u[:,own]-u[:,k]
    r=u[:,-1]-u[:,own]
    correction=u[:,-1]-u[:,-2]
    interaction=(u[:,-1]+u[:,0]-u[:,own]-u[:,k])*.5
    assert np.allclose(r,.5*(s-p)+interaction)
    return dict(consider=r,truth=s,private=p,other=interaction,
         final=correction,curve=correction-r/k,critical=(abs(lead-correction)<1.e-9),
         lead=lead,conf=conf,perfect=choose,correct=joint,
         both=joint.reshape(-1,2).all(1),full=choose.reshape(-1,2).all(1),
         classification=conf&(r>.01),acc=(d[best]+1.)*.5,
         price=.2*(1.-m[best])+fees[best],near=(d[best]>=.80-1.e-9),
         nearboth=(d[best]>=.80-1.e-9).reshape(-1,2).all(1),
         once=(d[best]>.79)&~choose)


def tests(work,cache):
    def get(w,age=1024,style='perfect',case='original'):
        return cache[w,age,style,case]
    a,b,f=map(get,[18,48,6])
    loss=lambda x,y:x.astype(float)-y
    src=[
        ('pair48',loss(a['both'],b['both']),'>',.15),
        ('pair6',loss(a['both'],f['both']),'>',.15),
        ('advocacy',pair(b['private']-a['private']),'>',.025),
        ('truth',pair(b['truth']-a['truth']),'abs<',.06),
        ('billing',pair(loss(get(48,style='per')['perfect'],b['perfect'])),'>',.20),
        ('transport',pair(loss(get(48,case='swap')['correct'],b['correct'])),'>',.10),
        ('reverse',pair(loss(a['correct'],get(18,case='swap')['correct'])),'>',.10),
        ('later',loss(get(18,4096)['both'],get(48,4096)['both']),'>',.05)]
    rows=[]
    for test,x,rel,v in src:
        stat=interval(x,len(src))
        lo=stat['lower']
        hi=stat['upper']
        passed=lo>v if rel=='>' else (lo>-v and hi<v)
        rows.append(dict(test=test,**stat,direction=rel,target=v,cleared=int(passed)))
    table(work,'margin_tests',rows)


def run(work):
    prices=[]
    for j in [0,4]:
        with np.load(work/f'dialect_{j}.npz') as z:
            v=z['even1024'][:,:,0]
            prices.append(float(((v[:,255]-v[:,0])*np.tile([1,-1],96)).mean()))
    charge=.5*(prices[0]-prices[1])
    assert abs(charge-.03226807164537603)<2.e-7
    rows=[]
    cache={}
    for j,w in [(0,48),(4,18),(8,6)]:
        with np.load(work/'margins'/f'dialect_{j}.npz') as z:
            for age in (1024,4096):
                x=z['neg'+str(age)].reshape(2*N,6,6,2).transpose(0,2,1,3).reshape(2*N,36,2)
                y=np.where(B[:,None,None]==1,z['pos'+str(age)],x)
                for style in NAMES:
                    steps=[('original',0.)]
                    if w!=6:
                        steps.append(('swap',charge if w==48 else -charge))
                    for case,rate in steps:
                        q=school(y,style,rate)
                        cache[w,age,style,case]=q
                        rows.append(dict(width=w,age=age,tariff=style,case=case,
                            charge=rate,**{k:h.mean() for k,h in q.items()}))
                # Already observed endpoints permit every coarser list with
                # 2k sites and k dividing five, with no interpolation.
                tiny=y[:,[0,5,30,35]]
                for style in ['perfect','per']:
                    q=school(tiny,style,k=1)
                    rows.append(dict(width=w,age=age,tariff=style,case='two',
                            charge=0.,**{k:h.mean() for k,h in q.items()}))
    tests(work,cache)
    table(work,'margin',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
