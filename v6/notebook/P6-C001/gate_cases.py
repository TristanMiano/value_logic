"""Price-record transfer and targeted changes of an earlier commitment."""
from gate import Job, rng, ball, experience, MIX
from gate_pilot import blind
import numpy as np


def rms(y):
    return np.mean(y*y)**.5


def clip(x):
    return x/np.maximum(1.,np.linalg.norm(x,axis=1,keepdims=True))


def reader(f,n=1024):
    # First n primitive sensor records of this learner's training stream.
    # Reissue its own quotes. Never ask for a true price for this fit.
    x,_,_,_=experience(f.job,96*128,0)
    x=x[:n]
    q=f.quotes(f.earlier(x))
    z=np.ones((n,1))
    def fit(a):
        t=np.linalg.lstsq(np.column_stack([a,z]),x,rcond=1.e-6)[0]
        return lambda h: clip(f.quotes(h)[:,:a.shape[1]]@t[:-1]+t[-1])
    return fit(q),fit(q[:,:1])


def controls(job,x,y,z):
    """Bilinear model on the first actual paid block, with no knowledge
    of the inspection rates or sensor frame. Case rows were in quarter units."""
    a,b,j,t=experience(job,96*128,0)
    m=len(a)//2
    one=j[:m,0]
    two=j[m:,0]
    sensor=x[:,:,None]*y[:,None,:]
    pair=a[m:,:,None]*b[m:,None,:]
    singles,combos=[],[]
    for k in range(4):
        L=np.linalg.lstsq(a[:m][one==k],t[:m][one==k],rcond=None)[0]
        U=np.linalg.lstsq(pair[two==k].reshape(-1,16),t[m:][two==k],rcond=None)[0]
        singles.append(L)
        combos.append(U)
    A=np.stack(singles,axis=0).reshape(4,4)
    T=np.stack(combos,axis=0).reshape(4,16)
    # Replace the earlier pair by a primitive of matching price vector.
    equivalent=sensor.reshape(-1,16) @ T.T @ np.linalg.pinv(A.T,rcond=1.e-9)
    return np.einsum("ni,ij,nj->n",equivalent,T[0].reshape(4,4),z)*.25


def answer(f,r,scalar,n=2048):
    x,y,z,fair=blind(f.job,n,source=210)
    h=f.combine(f.earlier(x),f.earlier(y))
    future=f.earlier(z)
    o=f.job.orient
    physical=(x@o)*(y@o)@o.T
    def value(state):
        return f.quotes(f.combine(state,future))[:,0]
    out=dict(margin=np.mean(abs(fair)))
    for k,p in {"used":value(h),"card":value(f.earlier(r(h))),
                "only":value(f.earlier(scalar(h))),
                "true":value(f.earlier(physical)),
                "direct":controls(f.job,x,y,z)}.items():
        error=np.where(abs(p)<1.e-9,.5,(p*fair<0).astype(float))
        out[k+"acc"]=1.-error.mean()
        out[k+"loss"]=abs(fair)@error/abs(fair).sum()
        out[k+"cash"]=abs(fair)@error/n
        out[k+"rms"]=rms(p-fair)
    return out


def foreign(f,r,n=1024):
    g=rng(f.job.seed,211)
    x,y=ball(g,n),ball(g,n)
    o=f.job.orient
    truth=(x@o)*(y@o)
    middle=f.combine(f.earlier(x),f.earlier(y))
    genuine=f.earlier(truth@o.T)
    mat=f.job.factors.T/4.
    # Dollars per potential payout. Only the new chain uses a non-training depth.
    out=dict(leaf=rms(f.quotes(f.earlier(x))-(x@o)@mat),
             pair=rms(f.quotes(middle)-truth@mat),
             sensor=rms(r(middle)@o-truth),
             state=rms(middle-genuine)/rms(f.earlier(x)))
    for depth in range(3,7):
        z=ball(g,n)
        if depth==3:
            new=f.earlier(r(middle))
        else:
            new=f.earlier(r(new))
        new=f.combine(new,f.earlier(z))
        middle=f.combine(middle,f.earlier(z))
        truth*=z@o
        if depth in (3,4,6):
            out["depth"+str(depth)]=rms(f.quotes(middle)[:,0]-truth.mean(1))
            out["list"+str(depth)]=rms(f.quotes(new)[:,0]-truth.mean(1))
            out["stakes"+str(depth)]=rms(truth.mean(1))
    return out


def offer(job,n):
    # One calibrated count quote moves; all the other count quotes,
    # including the unconditional price, stay fixed.
    g=rng(job.seed,212)
    mat=Job(job.seed,"count").factors/4.
    vec=np.linalg.inv(mat).T[g.integers(1,4,n)]
    vec/=np.linalg.norm(vec,axis=1,keepdims=True)
    alt=g.normal(size=(n,4))
    alt-=alt.mean(1,keepdims=True)
    alt-=(alt*vec).sum(1,keepdims=True)*vec
    alt/=np.linalg.norm(alt,axis=1,keepdims=True)
    sig=g.choice([-1.,1.],(n,1))
    p,q=ball(g,n,.35),np.full((n,4),.45)
    amount=.24
    change=amount*vec
    extra=amount*alt
    test=.90*sig*vec
    other=.90*sig*alt
    price=.24*.90*sig[:,0]/4.
    return p,q,change,extra,test,other,price


def intervention(f,n=768):
    o=f.job.orient
    p,q,d,e,test,other,amount=offer(f.job,n)
    h=lambda p:f.earlier(p@o.T)
    w=p*q
    old=f.combine(h(p),h(q))
    donor=f.combine(h(p+d/q),h(q))
    neutral=f.combine(h(p+e/q),h(q))
    shift=h(w+d)-h(w)
    noise=h(w+e)-h(w)
    scale=np.linalg.norm(shift,axis=1)/np.maximum(1.e-12,np.linalg.norm(noise,axis=1))
    patch=old+shift
    decoy=old+scale[:,None]*noise
    def price(x,z):
        return f.quotes(f.combine(x,h(z)))[:,0]
    before=price(old,test)
    after=price(donor,test)
    transfer=price(patch,test)
    foil=price(decoy,test)
    natural=price(neutral,test)
    late=price(patch,other)-price(old,other)
    prior=f.quotes(patch)-f.quotes(old)
    target=d@(f.job.factors.T/4.)
    fee=(w*test).mean(1)+amount/2
    up=amount>0
    flip=lambda v:(v>fee)==up
    valid=~flip(before)
    return dict(cross=np.mean(valid&flip(transfer)),whole=np.mean(valid&flip(after)),
                false=np.mean(valid&flip(foil)),
                allpass=np.mean(valid&flip(transfer)&flip(after)&~flip(foil)&~flip(natural)),
                downstream=np.mean(abs((transfer-before)/amount-1)),
                reference=np.mean(abs((after-before)/amount-1)),
                other=np.mean(abs(late/amount)),decoy=np.mean(abs((foil-before)/amount)),
                earlier=rms(prior-target),unconditional=rms(prior[:,0]))


def measure(f):
    a,b=reader(f)
    return {**answer(f,a,b),**foreign(f,a),**intervention(f)}
