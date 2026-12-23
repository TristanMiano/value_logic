"""Does a price charged before the assignment survive the information that resolves it?"""
from pathlib import Path
import sys
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'duty'))
import numpy as np
import torch as t
from day import cases
from repair import run
from jobs import F, D, EXTRA

@t.no_grad()
def quotes(net,b):
    # A plan where there is exactly one assignment. Compare light on and off.
    y = t.cat([b.O,b.old[:,1:1+EXTRA],b.G],1)
    def bid(x):
        a=x.clone()
        a[:,:,0]=1
        return (net.value(a)-net.value(x)).numpy()
    v = bid(y)
    parts = {'all':slice(None),'old':slice(0,EXTRA+1),
             'other':slice(1,EXTRA+1),'coast':slice(1+EXTRA,None)}
    r={}
    for k,s in parts.items():
        q=v[:,s]
        m=np.asarray(bid(y[:,s].mean(1,keepdim=True)))[:,0]
        lo,hi=q.min(1),q.max(1)
        r[k]=dict(point=q.mean(1),low=lo,high=hi,atmean=m,
            shift=m-q.mean(1),absolute=abs(m-q.mean(1)),
            above=np.maximum(0,m-hi),below=np.maximum(0,lo-m),
            above10=(m>hi+.10),below10=(lo>m+.10),
            reverse=((m<0)&(lo>.05))|((m>.05)&(hi<0)),
            spurious=((m>.15)&(np.abs(q).max(1)<.05)))
    p=bid(.5*(b.old[:,1:1+EXTRA]+b.O))
    u=.5*(v[:,1:EXTRA+1]+v[:,:1])
    r['pair']=dict(price=p.mean(1),point=u.mean(1),delta=np.abs(u-p).mean(1),
                   outside=(np.abs(u-p)>.05).mean(1))
    return r

def pilot(seed,n):
    for tag,s in cases():
        if tag not in ('within','cross','island','gate','mixed','independent','tanh','slim','wide','stable','early','weakgate'):
            continue
        net,b,*_=run(s,seed,n)
        r=quotes(net,b)
        print(tag,flush=True)
        for family in ('old','coast','all','pair'):
            print(family,' '.join(f'{float(v.mean()):.3f}' for k,v in r[family].items()),flush=True)


if __name__=='__main__':
    pilot(55410,48)
