"""Integrate a worst-policy lower bound for a single record. No simulation."""
from pathlib import Path
import argparse
from numba import njit
import numpy as np
from propagate import prepare, paid, weakest, triples


@njit
def lowerlaw(da,db,dc,ua,ub,uc):
    # Favorable X = agrees with positive, Y = differs from negative.
    # The lower law only has to satisfy four upward-event bounds.
    x,y = 1-ua,db
    w = max(0.,(db+dc-ua)/2)
    union = max(x,y,1-(ua+uc-db)/2)
    t = min(w,x,y)
    extra = max(0.,x+y-2*t)
    scale = min(1.,(union-t)/extra) if extra>0. else 0.
    a,b = (x-t)*scale,(y-t)*scale
    assert min(a,b,t,1-a-b-t)>-1e-10
    assert a+t<=x+1e-11 and b+t<=y+1e-11 and t<=w+1e-11 and a+b+t<=union+1e-11
    return 1-a-b-t,a,b,t


@njit
def push(p,m,t):
    for j in range(m+1,0,-1):
        p[j] = p[j]*(1-t)+p[j-1]*t
    p[0]*=1-t


@njit
def one(V, ids, n, i,j,k, lo, hi):
    # Convolve the two sets of single-comparison rows, and common rows jointly.
    na,nb = n[i,j],n[i,k]
    x,y = np.zeros(na+1),np.zeros(nb+1)
    x[0]=1.
    y[0]=1.
    both = np.empty((min(na,nb),4))
    lx,ly,m = 0,0,0
    for ix in range(n[i,i]):
        r = ids[i,ix]
        u,v = V[r,j], V[r,k]
        if u<0 and v<0:
            continue
        a,b,c = 5*i+V[r,i],5*j+u,5*k+v
        if v<0:
            push(x,lx,1-hi[a,b])
            lx+=1
        elif u<0:
            push(y,ly,lo[a,c])
            ly+=1
        else:
            both[m] = lowerlaw(lo[a,b],lo[a,c],lo[b,c],hi[a,b],hi[a,c],hi[b,c])
            m+=1
    assert lx+m==na and ly+m==nb
    joint = np.zeros((m+1,m+1))
    joint[0,0]=1.
    for l in range(m):
        a,b,c,d=both[l]
        for p in range(l+1,-1,-1):
            for q in range(l+1,-1,-1):
                f=a*joint[p,q]
                if p>0:
                    f+=b*joint[p-1,q]
                if q>0:
                    f+=c*joint[p,q-1]
                if p>0 and q>0:
                    f+=d*joint[p-1,q-1]
                joint[p,q]=f
    assert abs(joint.sum()-1.)<1e-10 and abs(x.sum()-1.)<1e-10 and abs(y.sum()-1.)<1e-10
    tail = np.zeros(ly+2)
    for a in range(ly,-1,-1):
        tail[a]=tail[a+1]+y[a]
    result=0.
    for p in range(m+1):
        for q in range(m+1):
            if joint[p,q]==0.:
                continue
            subtotal=0.
            for a in range(lx+1):
                # Need (p+a)/na + (q+b)/nb > 1 for a win, tie earns half.
                need = na*nb - (p+a)*nb-q*na
                if need<0:
                    subtotal+=x[a]
                elif need<=na*ly:
                    b=need//na
                    subtotal+=x[a]*(tail[b+1]+(.5*y[b] if need==b*na else 0.))
            result+=joint[p,q]*subtotal
    return result


@njit
def integrate(V,ids,n,T,lo,hi):
    result=np.zeros(T.shape[1])
    for z in range(len(result)):
        result[z]=one(V,ids,n,T[0,z],T[1,z],T[2,z],lo,hi)
    return result


def main(path):
    V,it,labs,n,joint,_,_=prepare(path)
    ids = np.zeros((100,n.max()),dtype=int)
    for i in range(100):
        ids[i,:n[i,i]] = np.flatnonzero(V[:,i]>=0)
    rank = np.argsort(-np.diag(n),kind="stable")
    z = np.arange(500)%5
    lo = np.abs(z[:,None]-z[None,:])/4.
    pairs = (n>=20)&~np.eye(100,dtype=bool)
    for h in [1,3,10,100]:
        hub,edges,_ = paid(rank[:h],V,n,joint)
        T,weight=triples(pairs if h==100 else pairs & ~edges,labs)
        print("hubs",h,"queries",len(np.unique(T[0])),flush=True)
        ref = integrate(V,ids,n,T,lo,lo)
        print("common",weight@ref,flush=True)
        for gap in [0.,.0001,.001,.01]:
            dist = weakest(V,n,joint,edges,gap,cuts=True)
            # Both directed bounds sum to an upper bound on disagreement,
            # with reverse relation exactly given by the marginal difference.
            hi = dist+dist.T
            assert np.min(hi-lo)>-1e-10
            rate=integrate(V,ids,n,T,lo,np.clip(hi,lo,1.))
            assert np.max(rate-ref)<1e-9
            print(gap,weight@rate,flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("archive",type=Path)
    main(a.parse_args().archive)
