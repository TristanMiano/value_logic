"""How much of what is valued is available to a stronger reader? P7-C006."""
import numpy as np
from carrier import learn,PERMS,measure
from support import table,Path
from concurrent.futures import ProcessPoolExecutor
import sys

SIGMAS=[0.,.0001,.001,.01,.1,.35]


def posterior(E,h,sig):
    inv=np.linalg.inv(E)
    z=h@inv.transpose(0,2,1)
    length=np.sqrt(np.sum(z**2,axis=-1)/3)
    base=np.log(length)
    if sig:
        logp=-.5*(base/sig+sig)**2-3*base-np.linalg.slogdet(E)[1][:,None]
        col=np.exp(logp-logp.max(0))
        w=col/col.sum(0)
    else:
        w=np.zeros_like(length)
        w[np.argmin(np.abs(base),axis=0),np.arange(len(h))]=1.
    q=w[...,None]*z
    return q.sum(0),(q@PERMS).sum(0),w


def audit(seed,labels,E,p,st,d=4096):
    rv=np.random.default_rng(seed)
    shape=E@E.transpose(0,2,1)
    dist=shape[: ,None]-shape[None]
    gap=np.linalg.norm(dist,axis=(-1,-2))+np.eye(24)*1.e10
    assert gap.min()>1.e-10
    rows=[]
    codes=rv.integers(0,len(E),d)
    dirs=rv.normal(size=(d,3))
    dirs*=np.sqrt(3.)/np.linalg.norm(dirs,axis=-1,keepdims=True)
    noise=rv.normal(size=(d,1))
    a2=.75*(1-p)**2+.125
    b2=.75*p*p+.125
    ab=.75*p*(1-p)
    for s in SIGMAS:
        q=dirs*np.exp(s*noise-s*s)
        u=(q[:,None,:]@PERMS[codes])[:,0]
        h=(E[codes]@q[...,None])[...,0]
        prices,goods,w=posterior(E,h,s)
        def av(x,y):return (x*y).mean()
        costq=av(prices-q,prices-q)
        costu=av(goods-u,goods-u)
        mixed=av(goods-u,prices-q)
        cost=a2*costq+b2*costu+2*st*ab*mixed
        if s==0:
            assert np.max(np.abs(w[codes,np.arange(d)]-1.))==0
            assert costq+costu<1.e-10
        v=dict(**labels,sigma=s,material=costu,archive=costq,
               identifier=np.mean(np.argmax(w,axis=0)==codes),log_sep=np.log10(gap.min()),
               cond=np.log10(np.linalg.cond(E).max()),bayes_gap=cost,
               net=a2+b2-cost,improve=labels['linear_gap']-cost)
        rows.append(v)
    return rows


def sample(seed):
    rows=[]
    for p,st in [(.36,0.),(.5,0.),(.64,0.),(.5,.55)]:
        for t,e,w in learn(seed,3,p,st):
            if t==480000 or (p==.36 and t in (2400,24000,120000)):
                r=measure(e,w,p,st)
                labels=dict(index=seed,p=p,stick=st,kind='learned',steps=t,
                            old=r['old'],goods=r['goods'],linear_gap=r['full']-r['value'])
                rows+=audit(seed+2000000,labels,e,p,st)
    for extent in (.025,1.):
        gains=np.exp(np.linspace(-extent,extent,len(PERMS)))
        gains/=np.sqrt(np.mean(gains**2))
        e=gains[:,None,None]*np.eye(3)
        p=.36
        # A specified linear recipient using only the mean centered quote.
        w=np.concatenate([np.repeat(((1-j)*gains.mean()*np.eye(3))[None],24,axis=0) for j in [p,0.,1.]])
        r=measure(e,w,p,0.)
        labels=dict(index=seed,p=p,stick=0.,kind='small' if extent<1 else 'large',
                    steps=0,old=r['old'],goods=r['goods'],linear_gap=r['full']-r['value'])
        rows+=audit(seed+2000000,labels,e,p,0.)
    return rows


def main(out,start,n,workers):
    import pandas as pd
    root=Path(out)
    keys=list(range(start,start+n))
    dest=root/'reads'
    dest.mkdir(parents=True,exist_ok=True)
    def path(i):return dest/(str(i)+'.csv')
    todo=[k for k in keys if not path(k).is_file()]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for k,rows in zip(todo,pool.map(sample,todo)):
            src=path(k).with_suffix('.tmp')
            pd.DataFrame(rows).to_csv(src,index=False)
            src.replace(path(k))
    raw=pd.concat([pd.read_csv(path(i)) for i in keys]).drop(columns='index')
    frame=raw.groupby(['kind','p','stick','steps','sigma']).mean().reset_index()
    table(out,'intensity_runs',frame.to_dict('records'))


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
