"""A direction forecast before the first amendment. P7-C003, Codex (GPT-6)."""
import numpy as np
from pathlib import Path
from itertools import combinations
from numba import njit
from measure import interval, table
from adoption_tests import states,founders
from spiral import vote,best,L,A
import sys

D=1.0125
a=1.25
R=.22
M=2.*D/R**2
C=2*a/M
basis=np.stack([states[:,ix].prod(axis=1) for r in range(1,5)
                for ix in combinations(range(4),r) if r!=1 or ix==(3,)])
assert basis.shape==(12,16)
assert np.allclose((basis@basis.T)/16.,np.eye(12))
assert np.allclose(basis@founders.T,0.)
ITEMS=('formed','veto','consensus','reversal','third','full','late','time','deviation','minvote')


@njit
def propose(z):
    out=np.empty_like(z)
    for i in range(len(z)):
        prev=z[i-1]
        v=z[i]+a*z[(i+1)%len(z)]+D*(prev@z[i])*prev
        length=prev@prev
        parallel=(prev@v)*prev/length if length>0 else prev*0.
        cross=v-parallel
        h=D*length
        u=parallel@parallel
        w=cross@cross
        p=1.
        if u/(1+h)**2+w>1.:
            lo,hi=1.,np.sqrt(u+w)
            for j in range(45):
                mid=.5*(lo+hi)
                if u/(mid+h)**2+w/mid**2>1.:
                    lo=mid
                else:
                    hi=mid
            p=hi
        out[i]=parallel/(p+h)+cross/p
    return out


@njit
def follow(z,dot,horizon):
    y=z.copy()
    rev=False
    first=-1.
    lowest=1.e30
    for j in range(horizon):
        b=propose(y)
        price=vote(y*R,b*R,M,C,dot)
        low=price.min()
        lowest=min(lowest,low)
        if low< -1.e-9:
            return y,1.,(1. if rev else 0.),first,lowest
        motion=np.max(np.abs(y-b))
        y=b
        if j<32 and np.sum(z*y)/len(z)<-.8:
            rev=True
        if first<0. and y.shape[1]>2 and np.sum(y[:,2:]**2)/len(z)>.5:
            first=j+1.
        if motion<1.e-12:
            break
    return y,0.,(1. if rev else 0.),first,lowest


def init(k,d,n=12,noise=.001,angular=.02,cancel=False):
    rng=np.random.default_rng([975148,k,n])
    theta=rng.uniform(-np.pi,np.pi)+rng.choice([-1,1])*np.arange(n)*2*np.pi/n
    theta+=angular*rng.standard_normal(n)
    u=rng.standard_normal((n,10))[:,:d-2]*noise/np.sqrt(max(1,d-2))
    if cancel:
        u-=u.mean(axis=0)
    z=np.column_stack([np.cos(theta),np.sin(theta),u])
    return np.ascontiguousarray(z/np.linalg.norm(z,axis=1,keepdims=True))


def physical(z,v):
    # Independent integration over the 16 project types and uniform private stake.
    n,d=z.shape
    u=founders[np.arange(n)%12]
    q=u+R*z@basis[:d]
    judge=u+R*v@basis[:d]
    maker=np.mean((1+q)/2*(judge+.5*(1-q))-
                  (1-q)/2*(judge-.5*(1+q)),axis=1)
    supplier=np.roll(q,1,axis=0)
    threshold=C-(supplier*q).mean(axis=1)
    assert abs(q).max()<1. and abs(threshold).max()<1.
    take=(1.-threshold)/2.
    buyer=take*((supplier*judge).mean(axis=1)+.5*(threshold+1.)-C)
    return maker+M*(buyer+C*np.roll(take,-1))


def calc(z,check,horizon=1024):
    n,d=z.shape
    U=founders[np.arange(n)%12]
    dot=(U*np.roll(U,1,axis=0)).mean(axis=1)
    approved=(vote(z*0.,R*z,M,C,dot)>1.e-10).all()
    q=z.mean(axis=0)
    perp=q.copy()
    perp[:2]=0.
    if check:
        p=propose(z)
        old=physical(z,z)
        assert np.allclose(physical(p,z)-old,vote(R*z,R*p,M,C,dot),rtol=0.,atol=1.e-10)
        if d==3 and n==12:
            alt=z*.45
            for i in range(n):
                y=alt.copy()
                best(y,A,L,i,True)
                assert np.linalg.norm(p[i]-y[i]/.45)<1.e-8
        h=np.linalg.qr(np.random.default_rng(4503).standard_normal((d,d)))[0]
        assert np.allclose(propose(z@h),p@h,rtol=0.,atol=1.e-9)
    if not approved:
        return np.array([0.]*7+[-1.,0.,0.])
    y,veto,early,time,low=follow(z,dot,horizon)
    w=y.mean(axis=0)
    dev=np.sqrt(np.sum((y-w)**2)/len(y))*R
    success=dev<.001
    unit=lambda x:x/max(1.e-18,np.linalg.norm(x))
    return np.array([1.,veto,float(success),early,
        float(success)*unit(perp)@unit(w),float(success)*unit(q)@unit(w),
        np.linalg.norm(w[2:]),time,dev,low])


def study(work):
    rows=[]
    def sample(name,d,n=12,noise=.001,angular=.02,cancel=False,count=48):
        data=np.stack([calc(init(k,d,n,noise,angular,cancel),k%37==0) for k in range(count)])
        terms=dict(zip(ITEMS,data.mean(axis=0)))
        good=data[:,7]>=0
        terms['time']=data[good,7].mean() if good.any() else np.nan
        rows.append(dict(name=name,d=d,n=n,sigma=noise,jitter=angular,balanced=int(cancel),
            groups=count,**terms,moved=good.sum()))
        return dict(zip(ITEMS,data.T))
    p={d:sample('main',d,count=256) for d in [2,3,4,6,12]}
    for n in [6,8,16,24,48]:
        sample('size',12,n)
    for s in (1.e-6,.001,.01,.1,.25):
        for cancel in [False,True]:
            sample('noise',12,noise=s,cancel=cancel)
    table(work,'direction',rows)
    X=p[12]
    diff=X['reversal']-p[2]['reversal']
    out=[]
    for tag,arr,target in [('consensus',X['consensus']-p[2]['consensus'],.7),
                           ('which',X['third'],.9),('extra',X['third']-X['full'],.5),
                           ('reversal',diff,.05)]:
        item=interval(arr,4)
        equiv=tag=='reversal'
        ok=(max(abs(item['lower']),abs(item['upper']))<target
            if equiv else item['lower']>target)
        out.append(dict(test=tag,**item,rule='within' if equiv else 'above',
            target=target,cleared=int(ok)))
    table(work,'direction_tests',out)


if __name__=='__main__':
    study(Path(sys.argv[1]))
