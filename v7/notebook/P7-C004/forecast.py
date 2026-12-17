"""What will six new members do to a founder's judgment?"""
from carry import *
from approval import kernel
from functools import lru_cache
from itertools import permutations
from math import prod as product

T=6
MENU=('one','angle','vote','back','direct2','direct3','direct6','pair','trio',
      'repeat','two','three','six','order','distinct','none','stays','oracle')
LOSSES=('energy','actual','pred','error','mae','mse','estimate','bias','absolute','squared',
        'annual','value','fixed','gap','preserve','rank','maximum','release','reserved',
        'diversity','expense','unit','under','good')
PRICE=1.20
RESERVE=24


def one(w,rel):
    return np.einsum('bkj,bkj->bj',w,rel@w)


def path(z,route):
    i=0
    a=np.eye(WIDTH)[None]
    for j in route:
        a=z[:,j,i]@a
        i=j
    return trans(a)@a,z[:,0,i]@a


def forecast(z,choices,steps,method):
    # Current coordinates i are the only remembered state of the
    # transmitted price. Q maps them back into those of the founder.
    @lru_cache(None)
    def recur(i,allowed,t):
        if t==0:
            return z[:,i,i],z[:,0,i]
        p=q=None
        for j in allowed:
            if method=='distinct':
                future=tuple(k for k in allowed if k!=j)
            elif method=='neighbors':
                future=tuple(k for k in choices if k!=j)
            else:
                future=choices
            f,g=recur(j,future,t-1)
            temp=z[:,j,i]
            h=trans(temp)@f@temp
            v=g@temp
            if p is None:
                p,q=h,v
            else:
                p+=h
                q+=v
        return p/len(allowed),q/len(allowed)
    out=recur(0,choices,steps)
    recur.cache_clear()
    return out


def predictions(z,w):
    assert z.shape[1]==2*T+1
    def score(pair):
        s,q=pair
        return one(w,s),1+one(w,s)-2*one(w,q)
    def approx(strength):
        return strength,1.-strength
    designated=tuple(range(1,T+1))
    truth=score(path(z,range(T+1,2*T+1)))
    # Last replication uses a fresh sample of positions for training but
    # the same price archive, required to define the transfer operation.
    a=path(z,[1])[0]
    angle=np.trace(a,axis1=-2,axis2=-1)[:,None]/WIDTH
    views={'one':approx(one(w,a)),
           'angle':approx(angle**T+0*w[:,0]),
           'vote':approx(one(w,a)**T),
           'back':score(path(z,(1,0,1,0,1,0))),
           'order':score(path(z,designated)),
           'none':approx(np.zeros_like(truth[0])),
           'stays':approx(np.ones_like(truth[0])),
           'oracle':truth}
    for m,first,second in [(2,'pair','two'),(3,'trio','three'),(6,'repeat','six')]:
        ids=designated[:m]
        views['direct'+str(m)]=score(forecast(z,ids,1,'repeat'))
        views[first]=score(forecast(z,ids,T,'repeat'))
        views[second]=score(forecast(z,ids,T,'neighbors'))
    views['distinct']=score(forecast(z,designated,T,'distinct'))
    assert set(views)==set(MENU)
    return truth,views


def decide(known,estimate):
    r,y=known
    s,f=estimate
    def utility(v):
        # Pay a fee h if h < v, otherwise rely on the six future transfers.
        # Uniform h in [0,PRICE]. Perfect information for the oracle only.
        u=np.clip(v,0.,PRICE)
        return (u*u/2+(PRICE-u)*y)/PRICE
    loss=utility(f)-utility(y)
    assert (loss>=-1.e-8).all()
    # Fixed protection budget per classroom. Share any threshold tie,
    # as if breaking ties without seeing future outcomes.
    def protect(u):
        u=u.round(9)
        limit=np.sort(u,axis=-1)[:,-RESERVE,None]
        h=u>limit
        eq=u==limit
        return h+(RESERVE-h.sum(-1,keepdims=True))*eq/eq.sum(-1,keepdims=True)
    seat=protect(f)
    exact=protect(y)
    best=(exact*y).sum(-1)/RESERVE
    paid=(seat*y).sum(-1)/RESERVE
    factor=paid-y.mean(-1)
    assert (factor<=best-y.mean(-1)+1.e-8).all()
    threshold=np.where(f>.60,.60,y)
    totals=[r,y,s,s-r,abs(s-r),(s-r)**2,f,f-y,abs(f-y),(f-y)**2,
            loss,utility(np.ones_like(y))-utility(f),threshold,
            threshold-np.minimum(.6,y),f>.60]
    cells=[factor,best-y.mean(-1),best-paid,(seat*exact).sum(-1)/RESERVE,
           f.std(-1),utility(f).mean(-1),y.std(-1),(f<y).mean(-1),
           np.maximum(y-.60,0.).mean(-1)]
    assert len(totals)+len(cells)==len(LOSSES)
    return np.stack([x.mean(1) for x in totals]+cells,axis=-1)


def run(folder):
    z,w=kernel(folder)
    truth,views=predictions(z,w)
    results=np.stack([decide(truth,views[i]) for i in MENU])
    assert results.shape==(len(MENU),len(NAMES)*6,len(LOSSES))
    np.savez(folder/'forecast.npz',results=results.reshape(len(MENU),2,3,len(NAMES),-1))


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        run(Path(sys.argv[1])/'chain'/str(n)/str(k))
        print(v,flush=True)
