"""Exploratory re-use of old validation groups; verify competitive gaps."""
import numpy as np
from schools import market
from panel import read,C,NAMES,SPLIT
from report import trip


def choices(v,all_controls):
    base=list(range(C) if all_controls else range(1))
    free=v[base].max(0)
    net=np.maximum(v[C:]-free,0)
    w=np.maximum(net[:,None,:],net[None,:,:]).mean(-1)
    one=w.diagonal()
    pair=w.max()
    entire=net.max(0).mean()
    best=w.max(0)
    eq=(w==best[:,None]) & (w==best[None,:])
    i,j=np.where(eq)
    p=w[i,j]-np.maximum(one[i],one[j])
    assert np.all(pair-w[i,j]<=p+1e-14)
    assert np.all(entire-w[i,j]<=6*p+1e-14)
    experts=v[np.r_[base,list(range(C,len(v)))]].argmax(0)
    active=len({a for a in experts if a>=len(base)})
    return active,p.min(),entire-one.max()


def route(v):
    plain=market(v,True)[0]
    def best(rows):
        return np.repeat(rows[np.argmax(v[rows].mean(1))],7)
    return np.stack([best(np.arange(C)),plain[0],plain[1],best(np.arange(C,len(v))),
                     best(np.arange(len(v))),v.argmax(0),v[:C+1].argmax(0)])


def main():
    d=read()
    v=d['cash'][:,:,:,:7]
    z=v[:SPLIT].mean(0)
    out=[]
    for i,g in enumerate(NAMES):
        r=route(z[i])
        out.append(v[SPLIT:,i][:,r,np.arange(7)].mean(-1))
        print(g,"active, minimum price, full minus one")
        for k in (False,True):
            print(k,choices(z[i],k))
        print("choices",r.tolist())
    z=np.stack(out,1)
    for j,k in [(1,0),(2,0),(2,1),(2,4),(2,6),(5,2),(3,0)]:
        print(j,k,trip(z[:,:,j]-z[:,:,k]))


if __name__=="__main__":
    main()
