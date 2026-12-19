"""Evaluate learned communication between succession roles. P7-C006."""
from carrier import PERMS,BASIS,steps,initialize,learn,measure,predictions,law,np
from support import Path,table
import sys
from concurrent.futures import ProcessPoolExecutor

ARCH=[(3,p,0.) for p in (.36,.47,.50,.53,.64)]+[
    (3,.36,.55),(3,.50,.55),(3,.64,.55),
    (6,.36,0.),(6,.50,0.),(6,.64,0.),(6,.5,.55)]
TIMES=[2400,24000,120000,360000,480000]


def symmetric(E):
    # Each role's linear message on unit old price coordinates, exact
    # covariance in the continuous environment, no alignment fitted to choices.
    return E.transpose(0,2,1).reshape(72,-1)/np.sqrt(24.)


def intervention(E,D,stick,seed):
    # Actual purchases on 12,288 new contracts with certified delivery.
    rng=np.random.default_rng(seed)
    n=12288
    old=rng.integers(0,24,n)
    new=rng.integers(0,24,n)
    new[rng.random(n)<stick]=0
    # Directed probes with old arrangements swapped and prices in goods fixed.
    high=rng.normal(size=(n,3))
    high*=np.sqrt(3.)/np.linalg.norm(high,axis=1,keepdims=True)
    idx=np.arange(n)
    f=predictions(E,D)[2]
    u=high@BASIS.T
    def use(i):
        w=f[new,i]@PERMS[i]
        return ((PERMS[new].transpose(0,2,1)@w@high[...,None])[...,0])@BASIS.T
    z=use(old)
    alt=use(rng.integers(0,24,n))
    q=(PERMS[old]@high[...,None])[...,0]@BASIS.T
    # Position whose sign disagrees with material value, substantial on both.
    bad=(z*u<0)&(np.abs(z)>.30)&(np.abs(u)>.30)
    loss=np.mean(np.sum(bad*(z*z-2*z*u),-1))/3
    return dict(bad=bad.mean(),price=loss,
                revive=(bad&(z*q>0)).mean(),
                reassign=(np.sign(z)!=np.sign(alt)).mean(),other=((alt-z)**2).sum(-1).mean()/6,
                audit=((z-u)**2).sum(-1).mean()/3)


def pair(e,d,other_e,other_d,prob,stick):
    def normalize(x):
        return x/np.linalg.norm(x)
    a,b=map(symmetric,[e,other_e])
    sa,sb=[np.linalg.qr(x)[0] for x in [a,b]]
    p,q=[predictions(*m) for m in ((e,d),(other_e,other_d))]
    _,mass,weights,*_=law(prob,stick)
    dist=((p-q)**2).sum((-2,-1)).mean(-1)/3
    return dict(aligned=np.sum((sa.T@sb)**2)/e.shape[1],
                cka=np.sum(normalize(a@a.T)*normalize(b@b.T)),
                difference=mass@dist@weights,tied=dist[2]@weights)


def learn_one(seed,d,p,st):
    fit=learn(seed,d,p,st)
    for t,e,w in fit:
        r=measure(e,w,p,st)
        yield t,e,w,r


def group(i):
    rows=[]
    for d,p,st in ARCH:
        for (age,e,w,r),(_,e2,w2,r2) in zip(learn_one(i,d,p,st),learn_one(i+1,d,p,st)):
            row={k:(r[k]+r2[k])/2 for k in r}
            rows.append(dict(index=i,width=d,prob=p,stick=st,steps=age,**row,
                             **pair(e,w,e2,w2,p,st)))
            if age==TIMES[-1]:
                a=intervention(e,w,st,i+3600000)
                b=intervention(e2,w2,st,i+3600001)
                rows[-1].update({k:(a[k]+b[k])/2 for k in a})
                rows[-1].update(high=max(r['goods'],r2['goods']),
                                low=min(r['goods'],r2['goods']))
    return rows


def main(out,start,n,workers):
    import pandas as pd
    dest=Path(out)/'carry'
    dest.mkdir(parents=True,exist_ok=True)
    keys=list(range(start,start+2*n,2))
    def name(i):return dest/(str(i)+'.csv')
    todo=[i for i in keys if not name(i).exists()]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,r in zip(todo,pool.map(group,todo)):
            file=name(i).with_suffix('.tmp')
            pd.DataFrame(r).to_csv(file,index=False)
            file.replace(name(i))
    raw=pd.concat([pd.read_csv(name(i)) for i in keys]).drop(columns='index')
    frame=raw.groupby(['width','prob','stick','steps']).mean().reset_index()
    table(out,'carry_runs',frame.dropna(axis=1).to_dict('records'))
    table(out,'carry_close',frame[frame.steps==TIMES[-1]].to_dict('records'))


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
