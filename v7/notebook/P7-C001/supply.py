"""Compare shared and independent suppliers while holding world and buyers fixed."""
import sys
from pathlib import Path
import numpy as np
from receipts import choose, pilot, receipts, rng, FEE
from contracts import interval, cell, save
from lessons import read, SIZES
from market import plain


def last(d, key, role, q, alt):
    i = cell(q)
    _,est,test = list(pilot(d,role,i,key))[-1]
    if alt:
        samples = plain(d,role,q,"m")[...,3:]
        est[...,3:] = list(receipts(samples,rng(key,790,i,role=="L")))[-1]
    k,paid,gain,regret = choose(est,test)
    outside = est[...,:3].argmax(-1)
    return k[...,:2], est[...,:2,:], test[...,:2,:], outside[...,:2]


def keys(a,b):
    paid = (a>=3) & (b>=3)
    return {"seller":paid & (a==b), "pair":paid & (a<5) & (b<5),
            "aligned":paid & (a==3) & (b==4),
            "win":paid & (a==3) & (b==3), "lose":paid & (a==4) & (b==4),
            "neither":(a<3) & (b<3)}


def cross(a,b):
    matched = (keys(a[:,0],a[:,1]),keys(b[:,0],b[:,1]))
    independent = (keys(a[:,0],b[:,1]),keys(b[:,0],a[:,1]))
    n=len(a)
    for k in matched[0]:
        x,y = [np.mean([v[k] for v in z],axis=0) for z in (matched,independent)]
        lo,hi = interval(x-y,alpha=.05)
        # Descriptive re-pairing across distinct worlds, no iid claim over these n(n-1) pairs.
        out = np.mean([keys(l[:,0,None],r[None,:,1])[k][~np.eye(n,dtype=bool)]
                       for l in (a,b) for r in (a,b)])
        yield dict(metric=k,shared=x.mean(),separate=y.mean(),mixed_world=out,
                   diff=(x-y).mean(),low=lo,high=hi)


def swapped(x,t,free):
    # Choose the preferred sign within the pair and assess imposing the other
    # sign at the original price. No re-estimation on the test pool.
    side = x[...,3:5].argmax(-1)
    test = lambda j: np.take_along_axis(t,j[...,None],axis=-1)[...,0]
    this = test(3+side)
    that = test(4-side)
    return dict(gap=(this-that).mean(-1),reserve=(that-test(free)-FEE).min(-1),
                choice_plus=(side==0).mean(-1))


def main(src, dest):
    rows, changes = [],[]
    for game in ("lines","count"):
        key=(game,101,32,True)
        a,b = [read(src/z,game,"control",32,101,64) for z in ("scores","alt")]
        for pool in ("m","t"):
            np.testing.assert_array_equal(a[pool+"_fit"][...,:3], b[pool+"_fit"][...,:3])
        for role,q in (("L",0.),("A",0.),("A",.025),("A",.1),("A",1.)):
            l,r = [last(z,key,role,q,alt) for alt,z in enumerate((a,b))]
            np.testing.assert_array_equal(l[3],r[3])
            for i,n in enumerate(SIZES):
                context = dict(game=game,role=role,q=q,examples=n)
                for row in cross(l[0][:,i],r[0][:,i]):
                    rows.append(dict(**context,**row))
                metrics = [swapped(est[:,i],test[:,i],outside[:,i])
                           for c,est,test,outside in (l,r)]
                for m in metrics[0]:
                    x=(metrics[0][m]+metrics[1][m])/2
                    lo,hi=interval(x,alpha=.05)
                    changes.append(dict(**context,metric=m,mean=x.mean(),low=lo,high=hi))
    dest.mkdir(parents=True,exist_ok=True)
    save(dest/"supply.csv",rows)
    save(dest/"replace.csv",changes)


if __name__=="__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
