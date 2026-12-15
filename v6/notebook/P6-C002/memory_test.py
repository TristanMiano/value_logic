"""A new buyer consumes the raw state returned by a price-only network."""
from memory import *
FMAX=.075


def profit(q,book,p):
    # Integrate over a random fee in [0, FMAX], uniform grid of safe offers.
    # One realized report (- or +), only the estimate for that reply governs
    # the action taken after buying. A decline uses a fair prior.
    know=receipts(q)
    buy=np.clip(book/FMAX,0,1)
    star=np.clip(know/FMAX,0,1)
    surplus=q[:,None,:]-TS[None,:,None]
    target=p[:,None,:]-TS[None,:,None]
    pre=np.maximum(0,surplus.mean(2))
    decline=surplus.mean(2)*(target.mean(2)>0)-pre
    hear=(surplus*(target>0)).mean(2)-pre
    charge=.5*FMAX*buy**2
    oracle=star*know-.5*FMAX*star**2
    value=buy*hear+(1-buy)*decline-charge
    acq=oracle-buy*know+charge
    use=buy*(know-hear)-(1-buy)*decline
    assert abs(value+acq+use-oracle).max()<1.e-12
    return dict(gain=value.mean(),max=oracle.mean(),ask=acq.mean(),use=use.mean(),
                buy=buy.mean(),want=star.mean(),fee=charge.mean(),
                all=hear.mean()-.5*FMAX,none=decline.mean(),
                price=np.abs(book-know).mean())


def score(q,p):
    # Fully observed branch, new decision against independent uniform payoff.
    return np.mean((p-q)**2)/2


def compare(m,out,key,q,z,mirror):
    s=probes(m,z)
    p=s['two']
    b=price(m,z)
    cur=profit(q,b,p)
    for k,v in cur.items():
        out[f'{key}_{k}']=v
    # Keep original memory and current offer, vary future readout or replace
    # the state by a real history with swapped underlying reply probabilities.
    z0=enter(m,q)
    r=estimate(m,z0)
    swap=estimate(m,mirror)
    controls=dict(main=p,primitive=r,opposite=swap,renamed=swap[:,::-1],
                  erase=q.mean(1,keepdims=True),probe=s['one'],peak=s['peak'])
    for k,y in controls.items():
        out[f'{key}_reg_{k}']=score(q,y)
        out[f'{key}_err_{k}']=np.abs(y-q).mean()
    for k,y in controls.items():
        if k in ('opposite','renamed','primitive'):
            out[f'{key}_paid_{k}']=profit(q,b,y)['gain']
    out[f'{key}_swap_bid']=np.mean(abs(price(m,mirror)-b))
    out[f'{key}_abs']=np.abs(q[:,0]-q[:,1]).mean()
    out[f'{key}_mirror']=np.abs(p[:,::-1]-swap).mean()
    out[f'{key}_std']=np.sqrt(z0.var(0).mean().item())
    out[f'{key}_drift']=np.sqrt((z-z0).square().mean().item())/out[f'{key}_std']
    out[f'{key}_cross']=np.sqrt((mirror-z0).square().mean().item())/out[f'{key}_std']
    out[f'{key}_free']=np.mean(receipts(q))


def data(rng,n):
    x=rng.beta(.52,.52,(n,2))
    y=rng.beta(.52,.52,(n,2))
    U=np.array([TABLES[g] for g in rng.choice(GATES,n)])
    return x,y,U


def boolean(m,out):
    a=np.array(list(product([0.,1.],repeat=4))).reshape(-1,2,2)
    x,y=a[:,0,:],a[:,1,:]
    misses=worst=0
    for g,V in TABLES.items():
        U=np.tile(V,(len(x),1))
        z=pair(m,enter(m,x),enter(m,y),U)
        diff=np.abs(estimate(m,z)-expected(x,y,U))
        out['miss_'+g]=np.sum(diff>=.5)
        misses+=out['miss_'+g]
        worst=max(worst,diff.max())
    out['misses']=misses
    out['worst']=worst
    # Four deterministic leaves and no re-encoding.
    a=np.array(list(product([0.,1.],repeat=8))).reshape(-1,4,2)
    for g in ('AND','NAND','XOR'):
        z=enter(m,a.reshape(-1,2))
        q=a.reshape(-1,2)
        for _ in range(2):
            U=np.tile(TABLES[g],(len(q)//2,1))
            z=pair(m,z[::2],z[1::2],U)
            q=expected(q[::2],q[1::2],U)
        out['four_'+g]=np.sum(abs(estimate(m,z)-q)>=.5)


def stack(m,out,rng,n):
    q=rng.beta(.61,.61,(n*8,2))
    z=enter(m,q)
    mirror=enter(m,q[:,::-1].copy())
    again=z
    for dep in [1,2,3]:
        U=np.array([TABLES[g] for g in rng.choice(GATES,len(q)//2)])
        q=expected(q[::2],q[1::2],U)
        z=pair(m,z[::2],z[1::2],U)
        mirror=pair(m,mirror[::2],mirror[1::2],U)
        again=pair(m,again[::2],again[1::2],U)
        y=estimate(m,again)
        yp=estimate(m,z)
        out['flipped'+str(dep)]=np.mean(abs(yp[:,::-1]-q))
        out['bid'+str(dep)]=np.mean(abs(price(m,z)-receipts(q)))
        out['raw'+str(dep)]=np.mean(abs(estimate(m,z)-q))
        out['reissue'+str(dep)]=np.mean(abs(y-q))
        # An explicit numerical conversion through marker bids, with extra calls.
        again=enter(m,y)
    compare(m,out,'deep',q,z,mirror)


@torch.no_grad()
def assess(m,seed,n=2048):
    out={}
    rng=np.random.default_rng(seed+710701)
    x,y,U=inputs(rng,n)
    u,v=enter(m,x),enter(m,y)
    z=pair(m,u,v,U)
    q=expected(x,y,U)
    out['first']=abs(price(m,u)-receipts(x)).mean()
    out['first_rate']=abs(estimate(m,u)-x).mean()
    out['seen']=abs(price(m,z)-receipts(q)).mean()
    out['seen_rate']=abs(estimate(m,z)-q).mean()
    out['proj_error']=abs(estimate(m,pair(m,u,v,np.tile(TABLES['LEFT'],(n,1))))-x).mean()
    c=U[:,0:1]
    out['cash_error']=abs(estimate(m,pair(m,u,v,np.tile(c,(1,4))))-c).mean()
    # A gate withheld both in isolation and within a circuit.
    x,y,U=data(rng,n)
    z=pair(m,enter(m,x),enter(m,y),U)
    mirror=pair(m,enter(m,x[:,::-1].copy()),enter(m,y[:,::-1].copy()),U)
    compare(m,out,'new',expected(x,y,U),z,mirror)
    boolean(m,out)
    stack(m,out,rng,n)
    crossing(m,out,rng,n)
    assert np.isfinite(list(out.values())).all()
    return out

def crossing(m,out,rng,n):
    # Vary the name of the valuable report, but both branches agree on it.
    # Left: A and B. Right: C, or (C paired with a sure event). A third AND
    # compares states whose underlying events have exactly the same payments.
    x=np.c_[rng.uniform(.70,.97,n),rng.uniform(.03,.25,n)]
    y=rng.uniform(.75,.99,(n,2))
    c=np.c_[rng.uniform(.77,.97,n),rng.uniform(.03,.25,n)]
    swap=rng.random(n)<.5
    for a in (x,y,c):
        a[swap]=a[swap,::-1]
    u=np.tile(TABLES['AND'],(n,1))
    left=pair(m,enter(m,x),enter(m,y),u)
    right=enter(m,c)
    sure=enter(m,np.ones_like(c))
    q=x*y*c
    truth=receipts(q)
    out['cross_mean']=np.mean(truth)
    for name,r in [('short',right),('padded',pair(m,right,sure,u)),
                   ('left',pair(m,right,sure,np.tile(TABLES['LEFT'],(n,1))))]:
        z=pair(m,left,r,u)
        bids=price(m,z)
        out['cross_'+name]=np.mean(abs(truth-bids))
        out['cross_'+name+'_mean']=bids.mean()
        # Expected regret for the bid alone with a uniform fee in [0,.10].
        fee=.10
        a=np.minimum(truth,fee)/fee
        b=np.minimum(bids,fee)/fee
        out['lost_'+name]=np.mean((a-b)*truth-.5*fee*(a*a-b*b))
        out['cross_rate_'+name]=abs(estimate(m,z)-q).mean()
