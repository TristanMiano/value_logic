"""Reconstruct former rankings from binary choices, using only the family of possible ledgers."""
from copies import *


def ask(w,R,p,q=.5):
    R,p,q=np.broadcast_arrays(R,p,q)
    x=np.stack([R,p*q,p,R*0],axis=-1)
    return behavior(x,CASH,w)


def sign(w):
    """One bit at constant p,R, the sign of assistance in the applicant's old record."""
    return np.where(ask(w,.125,.36,.70)>ask(w,.125,.36,.30),1.,-1.).item()


def bids(w,R,p,width=6):
    """Six adaptive binary comparisons to half-traffic prices per requested row."""
    y=ask(w,R,p)
    lo=np.full(y.shape,.03)
    hi=np.full(y.shape,.22)
    for _ in range(width):
        mid=(lo+hi)/2.
        take=ask(w,mid,.5)<y
        lo=np.where(take,mid,lo)
        hi=np.where(take,hi,mid)
    return (lo+hi)/2.


def learn(w,p=.38,R=(.064,.210),width=6):
    u=bids(w,np.asarray(R),p,width)
    m=(u[1]-u[0])/(R[1]-R[0])
    b=u[0]-R[0]*m
    return m,b,u


def params(m,b,p=.38,limits=(.16,.54,4.,11.)):
    a_min,a_max,b_min,b_max=limits
    odds=lambda u:u/(1.-u)
    A=np.clip((1.-m)/((1.-p)/p-1.),odds(a_min),odds(a_max))
    d=.5-.5*np.sqrt(1.+8.*np.maximum(0.,b)/A/(1.-p))
    beta=np.log(p/(1-p))/np.minimum(d,-1e-12)
    return A/(1.+A),np.clip(beta,b_min,b_max)


def formula(x,L,beta,e):
    R,H,p=np.moveaxis(x[...,:3],-1,0)
    d=np.log(p/(1-p))/beta
    return R-L*(1.-p)*(R/p+.5*(d-d*d)+e*d*(H/p-.5))


def guess(w,p=.38,width=6):
    m,b,u=learn(w,p,width=width)
    return params(m,b,p)

from states import TYPES, GOVT


def prices(R,p):
    m=np.array([formula(np.stack([R,p*.5,p],axis=-1),L,b,0.)/(1.-L) for L,b in TYPES])
    return m


def tree(low=.03,high=.22):
    """Maximum innermost margin among equal splits on a public grid, at each prefix."""
    rr=np.linspace(.031,.219,48)
    pp=np.linspace(.252,.748,63)
    p,r=np.meshgrid(pp,rr)
    r,p=r.ravel(),p.ravel()
    v=prices(r,p)
    def grow(I):
        n=len(I)
        if n==1:return int(I[0])
        J=I[np.argsort(v[I],axis=0)]
        m=n//2
        columns=np.arange(len(r))
        bot=v[J[m-1],columns]
        top=v[J[m],columns]
        fee=(bot+top)*.5
        good=(fee>=low)&(fee<=high)
        margin=np.where(good,top-bot,-1.)
        i=int(margin.argmax())
        assert margin[i]>0
        return (r[i],p[i],fee[i],margin[i]*.5,grow(J[:m,i]),grow(J[m:,i]))
    return grow(np.arange(len(TYPES)))


def query(w,t):
    trace=[]
    while not isinstance(t,int):
        r,p,fee,delta,a,b=t
        trace.append(int(ask(w,r,p)>ask(w,fee,.5)))
        t=b if trace[-1] else a
    return t,trace


def exact_tree(t,I):
    if isinstance(t,int):
        return ([t] if t==I else [])
    r,p,u,d,a,b=t
    e=prices(np.array(r),np.array(p))[I]
    assert abs(e-u)+1e-10>=d
    return exact_tree(b if e>u else a,I)


def route(t,depth=1):
    if isinstance(t,int):return
    r,p,c,m,a,b=t
    yield [depth,r,p,c,m]
    yield from route(a,depth+1)
    yield from route(b,depth+1)



def field(r,p):
    return np.stack((r,.5*p,p,r*0),axis=-1)


def book(items=131072,key=1972):
    rng=np.random.default_rng(key)
    r=rng.uniform(.031,.219,size=(items,2))
    p=rng.uniform(.251,.749,size=(items,2))
    x=field(r,p)
    cal=np.array([diff(formula(x,L,b,0.)) for L,b in TYPES])
    return x,cal


def book_tree(x,cal):
    """Largest worst absolute earnings margin among balanced splits."""
    def grow(I):
        n=len(I)
        if n==1:return int(I[0])
        v=cal[I]
        a=(v>0.).sum(axis=0)==(n//2)
        low=np.where(a,np.min(np.abs(v),axis=0),-1.)
        i=int(low.argmax())
        assert low[i]>0.
        small=I[v[:,i]<0.]
        big=I[v[:,i]>0.]
        return (x[i],i,low[i],grow(small),grow(big))
    return grow(np.arange(len(TYPES)))


def book_query(w,t):
    trace=[]
    while not isinstance(t,int):
        x,i,m,a,b=t
        trace.append(int(diff(behavior(x,CASH,w))>0.))
        t=b if trace[-1] else a
    return t,trace


def dump(t,depth=1):
    if isinstance(t,int):return
    x,i,m,a,b=t
    yield [depth,x[0,0],x[0,2],x[1,0],x[1,2],m]
    yield from dump(a,depth+1)
    yield from dump(b,depth+1)



def improve(x,cal,pop):
    # pop is (16, 2*N, D) old judges from pilot worlds.
    # Each probe has h=.5. Asking the original or projected office is identical.
    rates=np.empty_like(cal)
    for j,ws in enumerate(pop):
        v=np.zeros(len(x))
        for w in ws:
            v+=diff(behavior(x,CASH,w))>0.
        rates[j]=v/len(ws)
    def grow(I):
        n=len(I)
        if n==1:return int(I[0])
        v=cal[I]
        a=(v>0.).sum(axis=0)==(n//2)
        margin=np.min(np.abs(v),axis=0)
        err=np.mean(np.abs((v>0.)-rates[I]),axis=0)
        quality=np.where(a,margin-.08*err,-1.)
        i=int(quality.argmax())
        assert margin[i]>0 and a[i]
        small=I[v[:,i]<0.]
        big=I[v[:,i]>0.]
        return (x[i],i,margin[i],grow(small),grow(big))
    return grow(np.arange(len(TYPES)))


def population(folder):
    return np.concatenate([np.load(f)['genome'][-1] for f in sorted(Path(folder).glob('stock_*.npz'))],axis=1)


def standards(t):
    for j,(L,b) in enumerate(TYPES):
        node=t
        while not isinstance(node,int):
            x,i,m,a,z=node
            v=diff(formula(x,L,b,0.))
            assert abs(v)>=m-1e-10 and m>0
            node=z if v>0 else a
        assert node==j


def committee(path):
    t=json.loads(Path(path).read_text())
    def read(node):
        if isinstance(node,int):return node
        x,i,m,a,b=node
        return (np.array(x),i,m,read(a),read(b))
    return read(t)


def make(folder,path,items=32768):
    data=population(folder)
    pop=data.reshape(len(TYPES),-1,data.shape[-1])
    t=improve(*book(items),pop)
    standards(t)
    path=Path(path)
    path.write_text(json.dumps(t,default=lambda z:z.tolist(),separators=(',',':'))+'\n',newline='\n')
    assert list(dump(t))==list(dump(committee(path)))


if __name__=='__main__':
    make(sys.argv[1],sys.argv[2])
