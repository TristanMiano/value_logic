"""Score all moves after the reply or the reply and counter-reply."""
import numpy as np
from numba import njit
from league import setup, legal, capture, place, group, END


@njit(cache=True)
def counts(b,p,i,dirs):
    out=0
    for d in dirs:
        out+=capture(b,i,p,d)
    return 1+2*out


@njit(cache=True)
def short(src,loc):
    """A pass consumes a turn. Group the current margin on stopping."""
    n=src.shape[-1]
    w=n+2
    x,dirs=setup(n)
    after=x.copy()
    more=x.copy()
    vac=np.empty(loc.shape[1],np.int32)
    one=np.zeros_like(loc,dtype=np.uint32)
    two=np.zeros_like(one)
    nodes=0
    for j in range(len(src)):
        start=0
        total=0
        for r in range(n):
            for c in range(n):
                a=(r+1)*w+c+1
                x[a]=src[j,r,c]
                start+=x[a]
                if x[a]==0:
                    vac[total]=a
                    total+=1
        assert total==len(vac)
        for i in range(loc.shape[1]):
            a=loc[j,i]
            if a<0:
                continue
            after[:]=x
            h=(a//n+1)*w+a%n+1
            m=start+1+2*place(after,h,1,dirs)
            nodes+=1
            reply=0
            u,v=np.uint32(0xffffffff),np.uint32(0xffffffff)
            for q in range(-1, len(vac)):
                if q==-1:
                    h=-1
                else:
                    h=vac[q]
                    if not legal(after,h,-1,dirs):
                        continue
                if q==-1:
                    passing=True
                    for z in vac:
                        if legal(after,z,-1,dirs):
                            passing=False
                            break
                    if not passing:
                        continue
                more[:]=after
                m2=m if h<0 else m-1-2*place(more,h,-1,dirs)
                reply+=1
                nodes+=1
                u&=END[group(m2,n)]
                anyreply=False
                f=np.uint32(0)
                for z in vac:
                    if legal(more,z,1,dirs):
                        nodes+=1
                        f |= END[group(m2+counts(more,1,z,dirs),n)]
                        anyreply=True
                if not anyreply:
                    nodes+=1
                    f=END[group(m2,n)]
                v&=f
            assert reply>0
            one[j,i]=u
            two[j,i]=v
    return one,two,nodes
