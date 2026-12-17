"""After both prices become public, choose a channel before observing event order."""
from itertools import combinations,product
from pathlib import Path
import sys
import numpy as np
from toll import Pool

PAIRS=list(combinations(range(4),2))
PRICES=np.array(list(product(range(1,20,2),repeat=2)))
LEVELS=(0,1,2,3)


def tariff(pool,b):
    # Shape histories x price pairs x actions x role. Prices are in twentieths.
    denom=int(np.lcm(20,pool.L))
    y=np.rint(pool.prices(b)[0].T*denom).astype(int)
    diff=y[:,None,:]-PRICES[None,:,:]*(denom//20)
    actions=np.array(list(product(range(2),repeat=2)))
    regret=np.maximum(diff[:,:,None,:]*(1-2*actions[None,None,:,:]),0)
    outside=np.stack([regret[:,:,0],regret[:,:,3]],axis=2)
    raw=[]
    for i,j in PAIRS:
        x,z=regret[:,:,i],regret[:,:,j]
        gap=x.sum(2)-z.sum(2)
        piece=np.where(gap[:,:,None]<0,x,np.where(gap[:,:,None]>0,z,(x+z)*.5))
        raw.append(piece)
    options=np.concatenate([outside,np.stack(raw,axis=2)],axis=2)
    return options.reshape(len(y),-1)/denom


def group(pool,weight,raw):
    # q: domains x outcomes. Integrate over order given coarse reports.
    parts=[]
    prob=[]
    for i in range(pool.old.max()+1):
        idx=pool.old==i
        p=weight[:,idx]
        r=p.sum(1)
        prob.append(r)
        parts.append((p/r[:,None])@raw[idx])
    mass=np.stack(prob,1)/len(PRICES)
    x=np.stack(parts,1).reshape(len(weight),-1,len(PRICES),8,2)
    return x,mass[:,:,None,None]


def take(x,a):
    return np.take_along_axis(x,a[...,None,:],axis=-2)[...,0,:]


def chosen(x,j):
    return np.take_along_axis(x,j[...,None,None],axis=-2)[...,0,:]


def integrate(a,w):
    return (a*w).sum((1,2))


def early(law,p,fee):
    # A subscription to a later response. No transfer of money between customers.
    d=law[...,:2,:].argmin(-2)
    skip=integrate(take(law[...,:2,:],d),p)
    private=skip>fee
    base=np.minimum(skip,fee)
    j=law[...,2:,:].sum(-1).argmin(-1)
    report=integrate(chosen(law[...,2:,:],j),p)+fee/2
    accept=(report<base-1.e-12).all(1)
    return d,private,j,accept,base,report


def single(law,fee):
    d=law[...,:2,:].argmin(-2)
    skip=take(law[...,:2,:],d)
    private=skip>fee
    base=np.minimum(skip,fee)
    report=law[...,2:,:]+fee/2
    good=(report<base[...,None,:]-1.e-12).all(-1)
    cost=np.where(good,report.sum(-1),np.inf)
    j=cost.argmin(-1)
    accept=good.any(-1)
    return d,private,j,accept,base,chosen(report,j)


def calls(law,p,true,q,fee,which):
    # All output in service units per 1000 opportunities.
    flat=which=='reserve'
    if flat:
        d,priv,j,yes,base,report=early(law,p,fee)
        priv=priv[:,None,None,:]
    else:
        d,priv,j,yes,base,report=single(law,fee)
    outside=np.where(priv,fee,take(true[...,:2,:],d))
    purchase=chosen(true[...,2:,:],j)+fee/2
    if flat:
        expected=(base-report)*yes[:,None]
        v=integrate(outside,q)
        gain=(v-integrate(purchase,q))*yes[:,None]
        counts=yes.astype(float)
        better=(gain>1.e-12).all(1).astype(float)
    else:
        expected=integrate((base-report)*yes[...,None],p)
        v=integrate(outside,q)
        gain=integrate((outside-purchase)*yes[...,None],q)
        counts=integrate(yes[...,None],q)[:,0]
        better=integrate((yes&((outside-purchase)>1.e-12).all(-1))[...,None],q)[:,0]
        # One fixed receiver cannot strictly gain over a privately chosen constant.
        assert set(np.unique(j[yes])).issubset({2,3})
    subs=integrate(np.broadcast_to(priv,outside.shape),q).mean(1)
    assert np.all(expected>=-1.e-10)
    return np.stack([counts,better,subs,1000*v.mean(1),1000*gain.mean(1),
                     1000*expected.mean(1),1000*gain.min(1)],axis=1)


FIELDS=('buy','both_gain','private','expense','value','expect','smaller')
FEES=(.0001,.0005,.002,.01)
WAYS=('reserve','single')


def run(work,keys):
    pool=Pool()
    probs=[]
    est=[]
    for index in keys:
        rng=np.random.default_rng([39145,index])
        p,_=pool.density(rng)
        probs.append(p)
        est.append((rng.multinomial(4096,p)+.25)/(4096+.25*len(p)))
    rows=[]
    for b in LEVELS:
        raw=tariff(pool,b)
        actual,q=group(pool,np.array(probs),raw)
        learned,r=group(pool,np.array(est),raw)
        sheet=[]
        for x,mass in [(learned,r),(actual,q)]:
            grid=np.stack([[calls(x,mass,actual,q,f,mode) for f in FEES] for mode in WAYS])
            if b>=2:
                assert np.all(grid[1,:,:,0]==0)
                assert np.allclose(x[...,2:,:].sum(-1).min(-1),0)
            sheet.append(grid)
        rows.append(np.stack(sheet))
    block=np.stack(rows)
    dest=Path(work)/'late'
    dest.mkdir(exist_ok=True)
    for t,k in enumerate(keys):
        np.savez(dest/f'{k}.npz',x=block[...,t,:],columns=FIELDS)


def load(work,keys):
    out=[]
    for k in keys:
        with np.load(Path(work)/'late'/f'{k}.npz') as f:
            assert tuple(f['columns'])==FIELDS
            out.append(f['x'])
    return np.stack(out)


if __name__=='__main__':
    ix=list(map(int,sys.argv[2:]))
    for i in range(0,len(ix),12):
        run(sys.argv[1],ix[i:i+12])
