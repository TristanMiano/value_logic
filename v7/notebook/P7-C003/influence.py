"""Prospective transport to clustered markets. P7-C003, Codex (GPT-6)."""
from pathlib import Path
import numpy as np
import sys
from adopt import N,R,best,utility,spectral
from longer import derivative,common,step
from measure import contrasts,table


def draw(k):
    rng=np.random.default_rng([5737004,k])
    mask=np.zeros((N,N),dtype=bool)
    for s in range(0,12,3):
        ix=np.arange(3)+s
        mask[ix,np.roll(ix,1)]=True
        mask[s+rng.integers(3),(s+3+rng.integers(3))%12]=True
    block=np.arange(N)//3
    mask|=(block[:,None]!=block[None,:])&(rng.random((N,N))<.025)
    mask|=mask.T&(rng.random((N,N))<rng.uniform(0.,.4))
    L=mask*np.exp(.65*rng.standard_normal((N,N)))
    c=rng.uniform(.2,.3,(N,N))
    rho=rng.uniform(4.5,8.)
    noise=1.e-6*rng.standard_normal((N,2))
    return L,c,rho,noise


def market(k,method):
    L,c,rho,noise=draw(k)
    if method=='reciprocal':
        alt=(L+L.T)*.5
        c=np.divide(L*c+(L*c).T,2*alt,out=np.zeros_like(c),where=alt>0.)
        L=alt
    root,v=spectral(L*c)
    L*=rho/root
    A=L*c
    z=np.zeros((N,3))
    z[:,0]=.1*v/v.max()
    t=common(A,L,z)
    stats=derivative(t,A,L)
    known=np.isfinite(stats[0])
    neg=0.
    if known:
        neg=(A-L.T*t[:,None]*t[None,:]<0).sum()
        if k%7==0:
            validate(A,L,t,stats)
    z[:,1:]=noise
    accept=(utility(z,A,L)>1.e-12).all()
    prediction=known and stats[:2].max()>1.
    h=.1
    if method=='adapt' and prediction:
        h=.025 if stats[4]<=0 else min(.1,.5*stats[4])
    path=step(z*accept,A,L,np.array([1024,4096,16384]),h)
    u=utility(path,A,L)
    travel=np.sqrt(((path[:,1:]-path[:,:-1])**2).sum(axis=-1).mean(axis=(1,2)))
    p=path[-1]
    s=np.linalg.svd(p[-1],compute_uv=False)
    dev=np.sqrt((s[1:]**2).sum()/N)
    return dict(method=method,id=k,rho=rho,formed=int(accept),negative=neg,
        solved=int(known),angular=stats[0],radial=stats[1],realG=stats[2],
        realB=stats[3],threshold=stats[4],step=h,predicted=int(prediction),
        t1=travel[0],t2=travel[1],t3=travel[2],motion=int(travel[2]>.0001),
        deviation=dev,loss=(u[-1]< -1.e-8).mean(),worst=u[-1].min(),
        gain=u[-1].mean(),price=.5*(p**2).sum(axis=-1).mean())


def validate(A,L,t,stats):
    # Differentiate the three-variable constrained optimizer directly.
    x=np.zeros((N,3))
    x[:,0]=t
    D=2+L.T@(t*t)
    for d in [0,1]:
        block=[]
        for j in range(N):
            col=[]
            for z in [1.,-1.]:
                y=x.copy()
                y[j,d]+=z*2.e-6
                after=[]
                for i in range(N):
                    w=y.copy()
                    best(w,A,L,i,False)
                    after.append(w[i,d])
                col.append(np.array(after))
            block.append((col[0]-col[1])/4.e-6)
        J=np.asarray(block).T
        if d:
            exact=(A-L.T*t[:,None]*t[None,:])/np.maximum(2.,2.+(A@t)/R-D)[:,None]
        else:
            exact=((A-2*L.T*t[:,None]*t[None,:])/D[:,None])*((A@t)<R*D)[:,None]
        # Solver keeps a point still within 1e-10. Difference quotients
        # at weak couplings therefore have up to 5e-5 absolute error.
        assert np.max(abs(exact-J))<.0001


def report(work):
    records=[]
    for method in ['base','reciprocal','adapt']:
        records.extend(market(k,method) for k in range(256))
    table(work,'influence',records)
    def get(col,label='base'):
        return np.array([r[col] for r in records if r['method']==label],float)
    motion=get('motion')
    error=abs(motion-get('predicted'))
    contrasts(work,'influence_tests',[
        ('motion',motion,'>',.05),('error',error,'<',.08),
        ('improves',motion-error,'>',.05),
        ('reciprocal',motion-get('motion','reciprocal'),'>',.05)])


if __name__=='__main__':
    report(Path(sys.argv[1]))
