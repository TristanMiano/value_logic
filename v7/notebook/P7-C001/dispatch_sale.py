"""A specialist can post an answer under reversed labels at an extra charge."""
import sys
from pathlib import Path
import numpy as np
from dispatcher import file,save,Pairs,SEEDS,WIDTHS,FEE,U,ALL
from dispatch_scope import location

PRICES=(0,.005,.020,.040)
QS=(0,.05,.10,.20,.30,.50,1.)
NAMES=("decline","affine","narrow","wide","count","round","help","hurt",
       "clone","center","rival","exchange","reversed")
MENUS={
    "one":("decline","wide"),
    "tie":("decline","wide","help"),
    "same":("decline","wide","clone"),
    "mid":("decline","wide","center"),
    "ask":("decline","wide","exchange"),
    "options":("decline","wide","affine","narrow","exchange"),
    "priority":("decline","wide","affine","narrow","count","round",
                "help","exchange","clone","center","rival","reversed"),
}
# reversed reports the rival priority alone and binds to that decision, while
# exchange holds the original command fixed even after the extra information.


def offers(work,seed):
    models=[np.load(file(work,seed,w))[-1] for w in WIDTHS]
    with np.load(location(work,seed)) as a:
        count=a["count"]
    primary=models[-1]
    clone=np.load(file(work,701+(seed-701+32)%64,64))[-1]
    alt=primary[ALL^65535]
    c=U[:,0]-U[:,1]
    rule=U[:,0]
    return [(None,None)]+[(s,None) for s in models+[
        count, np.round(count*4), 32*rule-U[:,1],32*rule+U[:,1]]]+[
        (primary,z) for z in (clone,c,U[:,1],alt)]+[(alt,None)]


def codes(p,x,y):
    s=p.report(x)
    if y is None:return s,p.cell(s)
    second=np.sign(y[p.l]-y[p.r])
    second=np.where(second==0,p.second,second)
    # Use a separate fair action for a secondary tie, independent of the buyer's fallback.
    return s,p.cell(s)+30*(second[:,None]>0)


def evaluate(opts,cal,t):
    out=[]
    for x,y in opts:
        if x is None:
            out.append(np.zeros((2,3)))
            continue
        _,keys=codes(cal,x,y)
        rule=np.sign(np.bincount(keys.ravel(),weights=cal.d.ravel(),minlength=60))
        s,keys=codes(t,x,y)
        use=np.where(rule[keys]==0,t.ref,rule[keys])
        out.append([(use*t.d-t.base).mean(axis=0)/16,
                    (s[:,None]*t.d-t.base).mean(axis=0)/16])
    return np.array(out).transpose(1,2,0)


def collect(work,seed):
    opts=offers(work,seed)
    data=[]
    for stage,n in ((2,4096),(5001,8192),(5002,32768)):
        p=Pairs(seed,stage,n)
        # Independent secondary message coin.
        from dispatcher import rng
        p.second=2*rng(seed,stage+6000).integers(2,size=n)-1
        if stage==2:cal=p
        else:data.append(evaluate(opts,cal,p))
    np.save(work/"dispatch"/f"sale_{seed}.npy",np.array(data))


def report(work,out):
    x=np.array([np.load(work/"dispatch"/f"sale_{s}.npy") for s in SEEDS])
    assert x.shape==(64,2,2,3,len(NAMES))
    details=[]
    for i,name in enumerate(NAMES):
        k=x[:,1,:,:,i]
        details.append(dict(offer=name,A=k[:,0,0].mean(),local=k[:,0,1].mean(),
            locked=k[:,0,2].mean(),force=k[:,1,1].mean(),
            better=(k[:,0,1]>x[:,1,0,1,3]).sum(),
            extra=np.mean(k[:,0,1]-x[:,1,0,1,3]),
            lower=np.quantile(k[:,0,1]-x[:,1,0,1,3],.10)))
    save(out/"dispatch_offers.csv",details)
    rows=[]
    for label,menu in MENUS.items():
        ids=np.array([NAMES.index(k) for k in menu])
        for price in (PRICES if any((ids>=8)&(ids<12)) else [0]):
            fee=(ids!=0)*FEE+((ids>=8)&(ids<12))*price
            for q in QS:
                v=((1-q)*x[:,:,0]+q*x[:,:,1])[:,:,:,ids]-fee
                for ix,role in enumerate(("local","locked"),1):
                    a=v[:,:,[0,ix]]
                    k=a[:,0].argmax(-1)
                    chosen=ids[k]
                    j=chosen[:,1]
                    net=np.take_along_axis(a[:,1],k[...,None],axis=-1)[...,0]
                    av=net.mean(0)
                    both=(chosen!=0).all(1)
                    ext=(j>=8)&(j<12)
                    p=a[:,1,1].max(1)-net[:,1]
                    rows.append(dict(menu=label,price=price,q=q,role=role,
                        both=both.mean(),same=(both&(j==chosen[:,0])).mean(),
                        both_positive=(net.min(1)>0).mean(),paid2=ext.mean(),
                        A=av[0],B=av[1],lower=np.quantile(net[:,1],.1),
                        regret=p.mean(),**{name:(j==i).sum() for i,name in enumerate(NAMES)}))
    save(out/"dispatch_sellers.csv",rows)


if __name__=="__main__":
    work=Path(sys.argv[2])
    if sys.argv[1]=="run":
        for s in range(*map(int,sys.argv[3:5])):
            collect(work,s)
    elif sys.argv[1]=="report":report(work,Path(sys.argv[3]))
    else:raise ValueError(sys.argv[1])
