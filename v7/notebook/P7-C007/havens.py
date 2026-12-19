"""Find candidate regions by floating point search. Only barriers.py can validate."""
from pathlib import Path
import argparse
import numpy as np

from quay import Trader


def image(g,lo,hi,lower,upper):
    a = g[:,:,2:6]
    b = g[:,:,6:]
    mid = (hi+lo)*.5
    rad = (hi-lo)*.5
    u = mid@a.transpose(0,2,1) + (upper+lower)[None,:]*.5@b.transpose(0,2,1) + g[:,None,:,1]
    v = rad@np.abs(a.transpose(0,2,1)) + (upper-lower)[None,:]*.5@np.abs(b.transpose(0,2,1))
    return np.tanh(u-v),np.tanh(u+v)


def safe(l,h,sign):
    return (l[...,0]>.001)&(np.where(sign>0,l[...,1],-h[...,1])>.35*h[...,0]+.00001)


def find(g,band,scope='broad',start=(1,.65),relay=False):
    # Two histories. One closed region for each. Test all later switches at once.
    agent = Trader(g)
    s,h = start
    past = np.array([[1,1,s,h],[1,-1,s,h]])
    sign = past[:,1]
    if scope=='wide':
        bottom = [-1,-1.40]
        top = [1,1.40]
    elif scope=='broad':
        bottom = [-1,-.85]
        top = [1,.85]
    elif scope=='band':
        bottom = [s-.05,h-.05]
        top = [s+.05,h+.05]
    else:
        bottom = top = [s,h]
    lower = np.array([1,-band,*bottom])
    upper = np.array([1,band,*top])
    before = agent.see(past,6)
    ok = safe(before,before,sign)
    lo,hi = before.copy(),before.copy()
    ix = np.arange(len(g))
    def expand(g,lo,hi):
        x,y = image(g,lo,hi,lower,upper)
        if relay:
            for j,p in enumerate((1,-1)):
                u,v = image(g,lo,hi,np.array([1,p,*bottom]),np.array([1,p,*top]))
                x[:,j] = np.minimum(x[:,j],u.min(axis=1))
                y[:,j] = np.maximum(y[:,j],v.max(axis=1))
        return x,y
    for t in range(120):
        x,y = expand(g,lo,hi)
        if (t+1)%8==0:
            ok = ok & safe(x,y,sign)
            good = ok.all(axis=1)
            if not good.any():
                return None
            lo,hi,g,x,y,ok,ix = (v[good] for v in [lo,hi,g,x,y,ok,ix])
        changed = max((lo-x).max(),(y-hi).max())
        lo = np.minimum(lo,x-1e-6)
        hi = np.maximum(hi,y+1e-6)
        if changed < 0:
            break
    for width in (1e-4,1e-6,1e-8):
        L,H = lo-width,hi+width
        x,y = expand(g,L,H)
        good = safe(L,H,sign)&ok
        good &= np.all((x>L+1.e-9)&(y<H-1.e-9),axis=-1)
        # Both subsequent strong signals should cause rapid *appropriate* change.
        for trigger in [-1,1]:
            u = np.array([1,trigger,*bottom])
            v = np.array([1,trigger,*top])
            m,M = image(g,L,H,u,v)
            good &= safe(m,M,trigger)
        good = good.all(axis=1)
        if good.any():
            return ix[good],L[good],H[good],lower,upper
    return None


def search(folder,tasks,gen=-1,relay=False):
    reports = []
    for task in tasks:
        z = np.load(folder/'scratch'/('island_'+task+'.npz'))
        g = z['pop'][:,gen]
        for scope in ['wide','broad','band','fixed']:
            for amount in [.20,.10,.05,.01,0.]:
                r = find(g,amount,scope,relay=relay)
                if r is not None:
                    reports.append(dict(task=task,scope=scope,band=amount,n=len(r[0]),
                                        first=int(r[0][0])))
                    break
    return reports


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('tasks',nargs='+')
    args = p.parse_args()
    for row in search(args.folder,args.tasks):
        print(row,flush=True)
