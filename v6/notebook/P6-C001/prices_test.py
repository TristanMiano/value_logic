"""Pre-specified external comparison and lawful internal interventions."""
import numpy as np
from jobs import UNIT, frame, record, truth, from_prices, pair, evaluate_true, rand
from twins import challenge
from hedged import R, teaching


def recover(arm,rows=256):
    # Read the first records in the *actual* first training batch. The
    # pivot slice gives a 3x3 bilinear form in centered profile coordinates.
    a,c,z,d,target=teaching(arm,0,64*128)
    a,c,z,target=(x[:rows] for x in (a,c,z,target))
    x=a[:,:,None]*c[:,None,:]
    if arm.training=="varied":
        design=(x[:,:,:,None]*z[:,None,None,:]).reshape(rows,27)
        coeff=np.linalg.lstsq(design,target,rcond=None)[0].reshape(3,3,3) @ d[0]
    else:
        design=x.reshape(rows,9)
        coeff=np.linalg.lstsq(design,target,rcond=None)[0].reshape(3,3)
    rank=np.linalg.matrix_rank(design)
    assert rank==design.shape[1]
    op=np.zeros((4,4))
    op[0,0]=.5
    op[0,1:]=op[1:,0]=R*d[0]
    op[1:,1:]=.5*np.eye(3)+R*(coeff+coeff.T)/2
    sig,o=np.linalg.eigh(op)
    o=o*np.sign(o[0:1,:])
    assert np.max(abs(sig-arm.test)) < 1e-10
    if not arm.tied:
        assert np.max(abs(o-arm.o)) < 1.e-10
    return o


def transactions(arm,n=512):
    # i sensitive, j insensitive, k opposite, l fourth condition.
    g=rand(arm.seed,130)
    order=np.argsort(g.random((n,4)),axis=-1)
    i,j,k,l=order.T
    p=np.repeat(g.uniform(.30,.46,(n,1)),4,axis=1)
    q=np.repeat(g.uniform(.38,.62,(n,1)),4,axis=1)
    row=np.arange(n)
    p[row,l]=g.uniform(.42,.73,n)
    q[row,l]=g.uniform(.28,.72,n)
    a=.23
    h=np.eye(4)
    d=a*(h[i]+h[k]-h[j]-h[l])
    sign=g.choice([-1.,1.],n)
    e=a*(h[i]-h[k])*sign[:,None]
    # Purchase of two equiprobable bundles with a quarter of the
    # original job sold short. Each component is a direct root quote.
    m=sign*.30*q[row,i]*a*a/4.
    return p,q,i,j,k,d,e,m


def edits(f,arm,axes,n=512):
    o=arm.o
    p,q,i,j,k,d,e,m=transactions(arm,n)
    paid=lambda x:from_prices(x,o)
    def offer(w):
        def cond(s):
            return f(f(w,paid(.5+s*d)),paid(.5+s*e))[:,0]
        return .5*(cond(1.)+cond(-1.))-.25*w[:,0]
    def natural(side):
        return f(paid(p+.30*np.eye(4)[side]),paid(q))
    old=f(paid(p),paid(q))
    new=natural(i)
    delta=new-old
    direct=offer(new)
    before=offer(old)
    # Same Euclidean displacement and same unconditional price change
    # for all three patches, regardless of learned error in the donor.
    scale=pair(delta,axes[:,i].T)[:,None]
    def patch(side):
        return offer(old+scale*axes[:,side].T)
    corr,wrong,opposite=map(patch,[i,j,k])
    zero=offer(natural(j))
    reverse=offer(natural(k))
    # A correct decision at fee m/2 requires both sides of a crossing.
    def changed(x):
        return (x>m/2)!=(before>m/2)
    target=(m>0)
    valid=(before>m/2)!=target
    return dict(offer=np.mean(abs(m)),before=np.mean(abs(before/m)),
                true_change=np.mean(abs((direct-before)/m-1.)),
                patch=np.mean(abs((corr-before)/m-1.)),
                insensitive=np.mean(abs((wrong-before)/m)),
                opposite=np.mean(abs((opposite-before)/m+1.)),
                whole_null=np.mean(abs((zero-before)/m)),
                whole_opposite=np.mean(abs((reverse-before)/m+1.)),
                crosses=np.mean(valid&changed(direct)),
                repair=np.mean(valid&changed(corr)),
                decoy=np.mean(valid&changed(wrong)),
                joint=np.mean(valid&changed(corr)&~changed(wrong)&~changed(opposite)
                              &changed(direct)&~changed(zero)&~changed(reverse)))


def depth(f,arm,n=1024):
    g=rand(arm.seed,302)
    # New independent trials conditionally; compare resampling the
    # *operating condition* after each trial as a semantic shift.
    h=None
    p=np.ones((n,4))
    q=np.ones(n)
    out={}
    for step in range(1,9):
        pay=g.uniform(.1,.9,(n,4))
        p*=pay
        q*=pay.mean(1)
        u=from_prices(pay,arm.o)
        h=u if h is None else f(h,u)
        if step in (2,3,4,8):
            out["profile"+str(step)]=np.mean((truth(h,arm.o)-p)**2)**.5
            out["price"+str(step)]=np.mean(abs(h[:,0]-p.mean(1)))
            out["reset"+str(step)]=np.mean(abs(h[:,0]-q))
    return out


def held(f,arm):
    u,v,z,k,y=challenge(arm,2048,stream=301)
    h=f(u,v)
    pred=f(h,z)[:,0]
    probe=pair(h,z)
    margin=abs(y-k)
    def err(a):
        # Half for numerical ties.
        return np.where(abs(a-k)<1e-11,.5,((a-k)*(y-k)<0).astype(float))
    return dict(margin=margin.mean(),accuracy=1-err(pred).mean(),
                read=1-err(probe).mean(),loss=(err(pred)*margin).mean(),
                fraction=(err(pred)@margin)/margin.sum(),
                **{"absolute":np.mean(abs(pred-y))})


def exact(arm,axes):
    return lambda u,v:evaluate_true(u,v,axes)
