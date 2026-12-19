"""How much of two rated prices is needed to keep reporting one trade?
Deterministic rounded agents, with twin histories for average consequences.
"""
import sys
from itertools import product
from support import np, Path, table
from workshop_axes import model, forge, njit, A, B, AXES


@njit(cache=True)
def discrete(m,g):
    a=b=0.
    for _ in range(512):
        a,b,_,_,_=model(m,a,b)
    q=2*g+1
    x=np.repeat(np.arange(-g,g+1),q)
    y=np.arange(q*q)%q-g
    u,v=np.empty(q*q),np.empty(q*q)
    menu=np.empty(q*q,dtype=np.int32)
    gap=.60/g
    for k in range(q*q):
        t,z,i,j,h=model(m,a+gap*x[k],b+gap*y[k])
        u[k]=(t-a)/gap
        v[k]=(z-b)/gap
        menu[k]=16*i+4*j+h
    return x,y,u,v,menu


def controls(g,kind):
    if kind=='home':return [(0,0)]
    small=[(1,0),(-1,0),(0,1),(0,-1)]
    outer=list(product([-g//2,0,g//2],repeat=2))
    if kind=='near':return [(0,0)]+small
    if kind=='step':return outer+small
    extras=[(x+j,y) for x,y in outer for j in [.4999,-.4999]]
    if kind=='fine':return outer+small+extras
    if kind in ('thin','tenth','single'):
        d=dict(thin=.4999,tenth=.49,single=.499)[kind]
        return outer+small+[(d,0),(-d,0)]
    raise ValueError(kind)


@njit(cache=True)
def transitions(g,T,u,v):
    q=2*g+1
    nxt=np.empty((len(T),len(u)),dtype=np.int32)
    for k in range(nxt.shape[0]):
        for i in range(nxt.shape[1]):
            a=min(g,max(-g,int(np.floor(.5+T[k,0]+u[i]))))
            b=min(g,max(-g,int(np.floor(.5+T[k,1]+v[i]))))
            nxt[k,i]=(a+g)*q+(b+g)
    return nxt


@njit(cache=True)
def refine(labels,nxt):
    # Bucket candidate signatures, compare full signatures upon collision.
    n=q=len(labels)
    ctx=np.ones(2*n+1,dtype=np.int32)*-1
    remap=np.empty(q,dtype=np.int32)
    buckets=np.empty(q,dtype=np.int64)
    counts=np.zeros(q,dtype=np.int64)
    depth=np.zeros(q+1,dtype=np.int64)
    classes=labels.max()+1
    depth[0]=classes
    step=0
    while True:
        step+=1
        ctx.fill(-1)
        counts.fill(0)
        buckets[:]=labels
        # Integer overflow here can only change bucketing, never equivalence.
        for k in range(nxt.shape[0]):
            for i in range(n):
                buckets[i]=buckets[i]*1000003+labels[nxt[k,i]]
        num=0
        for i in range(n):
            s=buckets[i]%len(ctx)
            while True:
                j=ctx[s]
                if j==-1:
                    remap[i]=num
                    ctx[s]=i
                    num+=1
                    break
                if labels[i]==labels[j]:
                    same=True
                    for k in range(nxt.shape[0]):
                        if labels[nxt[k,i]]!=labels[nxt[k,j]]:
                            same=False
                            break
                    if same:
                        remap[i]=remap[j]
                        break
                s=(s+1)%len(ctx)
            counts[remap[i]]+=1
        depth[step]=num
        if num==classes:
            return remap.copy(),depth[:step+1].copy(),counts[:num].copy()
        labels[:]=remap
        classes=num


def entropy(mass):
    prob=mass[mass>0]/mass.sum()
    return -np.sum(prob*np.log2(prob))


def paired(nxt,g,x,menu,seed,n=4096):
    rng=np.random.default_rng(seed)
    q=2*g+1
    ix=rng.integers(q,size=n)
    a=ix*q+rng.integers(q,size=n)
    b=ix*q+rng.integers(q,size=n)
    bad=np.zeros(n,dtype=bool)
    first=0.
    cut=0.
    excess=np.zeros(n)
    arch=np.zeros(n,dtype=bool)
    for j in range(32):
        k=rng.integers(len(nxt),size=n)
        a=nxt[k,a]
        b=nxt[k,b]
        d=(x[a]>=0)!=(x[b]>=0)
        if j==0:first=d.mean()
        bad|=d
        if j==3:cut=bad.mean()
        excess+=d*(abs(x[a])+abs(x[b]))*.3/g
        arch|=menu[a]!=menu[b]
    return dict(first=first,four=cut,random=bad.mean(),cost=excess.mean()/32,menu=arch.mean())


def aggregate(g,classes,depth,counts):
    q=2*g+1
    n=q*q
    distinct=classes.reshape(q,q)
    split=np.mean(np.ptp(distinct,axis=1)>0)
    # Conditional entropy given the full old first price.
    ordered=np.sort(distinct,axis=1).astype(np.int64)
    ordered[1:]+=len(counts)*np.arange(1,q)[:,None]
    stops=np.nonzero(np.diff(ordered.ravel()))[0]+1
    group=np.diff(np.r_[0,stops,n])
    cond=entropy(group)-np.log2(q)
    return dict(states=n,count=depth[-1],ratio=depth[-1]/n,
                bits=np.log2(depth[-1]),rate=np.log2(depth[-1])/np.log2(n),
                extra=np.log2(depth[-1]/q),mean=entropy(counts),split=split,
                cond=cond,active=1-(group@group)/q**3,
                horizon=len(depth)-2,
                **{'stage'+str(k):depth[min(len(depth)-1,k)]
                   for k in [1,2,4,8,16,32]})


def profile(seed,g,f,kind,data,inspect=False):
    q=2*g+1
    x,y,u,v,menu=data
    T=np.array(controls(g,kind),float)
    price=f*x+(1-f)*u
    nxt=transitions(g,T,price,v)
    labels=(x>=0).astype(np.int32)
    classes,depth,counts=refine(labels.copy(),nxt)
    if inspect:return nxt,labels,classes,depth
    meta=aggregate(g,classes,depth,counts)
    return dict(index=seed,q=q,alpha=f,scope=kind,
                max_move=np.abs(price-x).max(),
                lattice=int((np.floor(.5+price)==x).all()),
                independent=int((np.ptp(nxt.reshape(len(T),q,q)//q,axis=2)==0).all()),
                **meta,**paired(nxt,g,x,menu,seed+1000000))


def estimate(seed,settings):
    _,m,distinct_ratios=forge(seed,all_ratios=True)
    from functools import lru_cache
    @lru_cache(None)
    def data(g):return discrete(m,g)
    return [dict(distinct=int(distinct_ratios),**profile(seed,g,f,t,data(g))) for g,f,t in settings]


def run(out,start,n,workers,settings):
    import pandas as pd
    from concurrent.futures import ProcessPoolExecutor
    from functools import partial
    folder=Path(out)
    folder.mkdir(parents=True,exist_ok=True)
    fun=partial(estimate,settings=settings)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        z=pd.DataFrame([v for d in pool.map(fun,range(start,start+n)) for v in d])
    z.to_csv(folder/'full.csv',index=False)
    avg=z.drop(columns=['index']).groupby(['q','scope','alpha'],sort=False).mean()
    table(out,'digital_avg',avg.reset_index().to_dict('records'))
    return z


if __name__=='__main__':
    settings=list(product([8,32,128],[0.,.5,.98,.999,1.],
                          ['home','near','step','thin','fine']))
    run(sys.argv[1],*map(int,sys.argv[2:]),settings)
