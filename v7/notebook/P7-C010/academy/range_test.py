"""Exact set of contrasts for every joint assignment, numerical price fit."""
from itertools import permutations
from grader import *
from base import check_finite


def menu(ids):
    ts,delta=course(ids)
    rows=read(HERE/'tables/lotteries.csv')
    buyers=load(HERE/'tables')
    total=[]
    for k in ids:
        r=rows[k]
        pair=buyers[int(r['key'])]
        directions=[tuple(map(int,z.split(':'))) for z in r['questions'].split()]
        x,y=[[answer(u,t) for t in directions] for u in pair]
        n=len(directions)
        rem=[[F(1)]*(n+1),[a[0] for a in x]+[F(0)],[a[0] for a in y]+[F(0)]]
        if n==4:
            rem.append([a[1]-b[1] for a,b in zip(x,y)]+[F(0)])
        w=weights(rem,n)
        entries=sorted((a[2],p) for a,p in zip(x,w))
        positions=entries+[(0,0)]*(4-n)
        assert np.allclose(ts[len(total)],[float(x[0]) for x in positions])
        total.append([float(x[1]) for x in positions])
    choices=[]
    for perm in permutations(range(4)):
        weights0=np.asarray(total)[:,list(perm)]
        c=weights0.cumsum(1)
        pick=(2*(np.minimum(c,.5)-np.minimum(c-weights0,.5))-weights0)
        choices.append(pick[:,np.argsort(perm)])
    allplans=np.stack(choices,axis=1)
    assert np.max(np.abs(allplans.sum(-1)))<1.e-13
    assert np.max(abs(allplans[:,-1]-delta))<1.e-13
    return ts,allplans


@torch.no_grad()
def values(p,ts):
    h=np.array([.60,-.60])[None,:,None,None,None,None]
    x=np.array([0.,.4,-.4,.85,-.85,.15,-.15])[None,None,:,None,None,None]
    m=np.array([0.,.3,-.3])[None,None,None,:,None,None]
    y=np.array([.85,-.85])[None,None,None,None,:,None]
    t=ts[:,None,None,None,None,:]
    req=terms(1.,h,m,0.,x,y,t,1.,'joint')[0]
    q=forward(ten(req.reshape(len(ts),-1,12)),p)[...,0].cpu().numpy().astype(float)
    q=q.reshape(req.shape[:-1])
    orient=(q[:,:,:,:,0]-q[:,:,:,:,1])*np.array([1.,-1.])[None,:,None,None,None]
    return orient.reshape(len(ts),-1,4)


def fit(b,c):
    # Support every real slope. Near-zero deltas are set exactly zero only
    # below roundoff. Each menu also has a nonzero bid-sorted slope.
    b,c=np.broadcast_arrays(b,c)
    b,c=b.reshape(len(b),-1),c.reshape(len(b),-1)
    nz=np.abs(b)>1.e-13
    assert np.all(nz.any(1))
    low=np.zeros(len(b))
    high=np.abs(c).max(1)
    def bounds(v):
        l=c*np.sign(b)-v[:,None]
        u=l+2*v[:,None]
        lower=np.where(nz,l/np.where(nz,np.abs(b),1.),-np.inf).max(1)
        upper=np.where(nz,u/np.where(nz,np.abs(b),1.),np.inf).min(1)
        ok=(lower<=upper)&(np.where(nz,0.,np.abs(c)).max(1)<=v)
        return lower,upper,ok
    for _ in range(41):
        mid=(low+high)/2
        ok=bounds(mid)[2]
        high=np.where(ok,mid,high)
        low=np.where(ok,low,mid)
    l,u,good=bounds(high+1.e-13)
    price=(l+u)/2
    error=np.abs(c-b*price[:,None]).max(1)
    check_finite(error,price)
    assert np.max(abs(error-high))<1.e-10 and np.all(good)
    return error,price


def loss(p,ts,plans):
    c=values(p,ts)@plans.transpose(0,2,1)
    b=.85*(ts[:,None,:]@plans.transpose(0,2,1))
    err,price=fit(b,c)
    pair=fit(b[:,:,-1],c[:,:,-1])[0]
    fixed=fit(b,c[:,:1])[0]
    zero=np.abs(c).max((1,2))
    bonus=np.abs(c-.15*b).max((1,2))
    assert np.all(np.maximum(pair,fixed)<=err+1.e-10)
    return dict(full=err,fit=price,small=(err<=.008),large=(err<=.03),
            fixed=fixed,pair=pair,easy=(fixed<=.008),zero=zero,bonus=bonus)


def run(out,keys):
    ts,plans=menu(np.arange(len(keys))*4+3)
    data=feedback(keys)
    rows=[]
    panels={}
    for old,law in enumerate([Law(mix=0.,free=1.),Law(crossed=True,free=1.,person=.25)]):
        init=training(keys,64,law,'joint')
        for label,amount,who in [('old',-1,-1),('money',0,0),('cash',16384,0),('bonus',16384,1)]:
            p=init if amount<0 else branch(init,data,who,amount)
            z=loss(p,ts,plans)
            panels[old,label]=z
            rows.append(dict(history=old,stage=label,**{k:v.mean() for k,v in z.items()}))
        print(old,flush=True)
    a,r=panels[0,'bonus'],panels[0,'cash']
    tests=[]
    for old in (0,1):
        z=panels[old,'bonus']
        tests.extend([('tight_'+str(old),z['small'],'<',.25,True),
                       ('loose_'+str(old),z['large'],'>',.60,True)])
    tests.extend([('value',a['zero']-a['bonus'],'>',.008),
                  ('cash',r['bonus']-r['zero'],'>',.008),
                  ('pair',a['pair'],'>',.010)])
    table(out,'authority_fit',rows)
    grade(out,'limits',tests,keys)


if __name__=='__main__':
    run(sys.argv[1],np.arange(95600,95728))
