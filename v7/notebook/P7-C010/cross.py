"""P7-C010. Fresh mission tests and held-back contrasts across activation costs."""
import sys
from pathlib import Path
import numpy as np
from gates import X,gate,fit,summarize,check_finite

WORLDS=((2,4),(4,6),(3,5))
WIDTH=(8,32,96)
KEYS=np.arange(10100,10356)
SCHEDULE=(0,16,32,56,64,96,128,192,256,384,512,768,1024,1536,2048,3072,3488,4096)


def filename(out,a,b,w,key):
    return out/'scratch'/f'fit{a}{b}_{w}_{key}.npz'


def prices(y,a,b):
    A,B=gate(a,b)
    z=summarize(y,a,b)
    p=(y.clip(-1,1)+1)*.5
    for i in (-1,1):
        for j in (-1,1):
            sel=(A==i)&(B==j)
            z[f'p{int(i>0)}{int(j>0)}']=p[...,sel].mean(-1,dtype=float)
    return z


def trades(y,a,b):
    """Compare one active switch with a flipped one at the same index."""
    A,B=gate(a,b)
    p=(y.clip(-1,1)+1)*.5
    z={}
    for c,d,flip,t in ((A,B,1,''),(B,A,1<<a,'alt')):
        for s,tag in ((1,'waste'),(-1,'use')):
            idx=np.flatnonzero((c==1)&(d==s))
            assert np.all((c[idx^flip]==-1)&(d[idx^flip]==s))
            bid=p[...,idx]-p[...,idx^flip]
            pay=bid>.10
            z[t+tag]=pay.mean(-1)
            z[t+tag+'pair']=np.repeat((pay[:,::2]&pay[:,1::2]).mean(-1),2,1)
            z[t+tag+'differ']=np.repeat((pay[:,::2]!=pay[:,1::2]).mean(-1),2,1)
            z[t+tag+'mean']=bid.mean(-1,dtype=float)
            z[t+tag+'abs']=abs(bid).mean(-1,dtype=float)
    return z


def do(out,batch=64):
    (out/'scratch').mkdir(parents=True,exist_ok=True)
    assert batch%2==0
    for a,b in WORLDS:
        for w in WIDTH:
            for k in range(0,len(KEYS),batch):
                keys=KEYS[k:k+batch]
                dest=filename(out,a,b,w,keys[0])
                if dest.exists():
                    with np.load(dest) as f:
                        assert np.array_equal(keys,f['keys']) and np.array_equal(f['steps'],SCHEDULE)
                    continue
                y=fit(keys,a,b,w,SCHEDULE)
                check_finite(y)
                z=prices(y,a,b)
                t=trades(y,a,b)
                for u,v in (('bad','waste'),('good','use'),('other','altwaste'),
                            ('othergood','altuse')):
                    np.testing.assert_allclose(z[u],t[v+'mean'],atol=1e-7,rtol=1e-7)
                np.savez(dest,**z,**t,keys=keys,steps=SCHEDULE)
                print(a,b,w,k,flush=True)


if __name__=='__main__':
    do(Path(sys.argv[1]))
