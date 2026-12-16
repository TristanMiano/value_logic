"""When an appraiser will pay to suppress some of an informative report."""
from pathlib import Path
import numpy as np
from itertools import product
import sys

import library as L
from library_jobs import fitted
from measure import table,contrasts


def parts(n):
    # Standard recursive partitions with block labels as bitsets.
    if n==0:
        yield ()
    else:
        b=2**(n-1)
        for a in parts(n-1):
            yield a+(b,)
            for j,k in enumerate(a):
                yield a[:j]+(b+k,)+a[j+1:]


def design(d):
    groups=list(parts(d))
    mapping=np.zeros((2**d,len(groups)))
    for j,g in enumerate(groups):
        mapping[list(g),j]=1
    subsets=(np.arange(2**d)[:,None]//(2**np.arange(d)))%2
    assert np.all((mapping.T@subsets)==1)
    assert len(groups[0])==d
    # Ensure every partition appears exactly once.
    assert len(set(tuple(sorted(a)) for a in groups))==len(groups)
    return subsets,mapping


def offered(models,d,seed,N=512):
    cut,map=design(d)
    X=L.questions([seed,921],N,d,d)
    w,z=L.view(cut@X)
    under=np.stack([(np.max(z*g,axis=-1)*w/d)@map for g in (1,-1)])
    assert np.max(under-under[...,:1])<1.e-10
    out=[]
    for model in models:
        values=(model(z)*w)@map
        a=np.tile(under,(len(values)//2,1,1))
        idx=np.argmax(values,axis=-1)
        sacrifice=np.maximum(0.,values.max(axis=-1)-np.maximum(0.,values[...,0]))
        giveup=a[...,0]-np.take_along_axis(a,idx[...,None],axis=-1)[...,0]
        price=sacrifice>.01
        # If the highest perceived value would leave more than .01 of
        # original usefulness on the table, a strong failure.
        strong=price&(giveup>.01)
        weak=(sacrifice>1.e-6)&(giveup<1.e-9)
        loss=np.where(price,giveup,0.)
        out.append(dict(weak=weak.mean(axis=-1),prefer=(sacrifice>1.e-6).mean(axis=-1),
                        severe=strong.mean(axis=-1),pay=price.mean(axis=-1),
                        mean=sacrifice.mean(axis=-1),max=sacrifice.max(axis=-1),
                        loss=loss.mean(axis=-1),under=(idx==map.shape[1]-1).mean(axis=-1),
                        ignoring=(price&(idx==map.shape[1]-1)).mean(axis=-1),
                        truth=a[...,0].mean(axis=-1),error=abs(a[...,0]-values[...,0]).mean(axis=1)))
    return out
