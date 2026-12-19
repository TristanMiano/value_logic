"""Prices and alternative launches for an initially missing occupation."""
from support import np,Path,table,grade
from guild import njit,B
from scipy.optimize import brentq,minimize_scalar

OWN=.32
N=500


def offer(p,n=N,a=OWN,b=B):
    # First junior conditional on own presence in the set supporting seniors.
    m=(1.+(n-1)*p)/n
    m2=m*m+(n-1)*p*(1-p)/n**2
    return b*a*a*(1+b*m+(.5*b)**2*m2)


def optimum(n=N,a=OWN,b=B):
    fair=brentq(lambda p:offer(p,n,a,b)-p,0.,1.)
    def margins(p):
        direct=p-offer(p,n,a,b)
        return (p-fair)*2*b*a*a,direct*p,.5*direct**2
    def net(p,j):
        v=margins(p)
        return v[0]-v[j]
    plans={'fair':fair}
    for j,tag in [(1,' posted'),(2,' personal')]:
        opt=minimize_scalar(lambda z:-net(z,j),method='bounded',bounds=(fair,1.)).x
        plans[tag.strip()]=opt
        plans[tag.strip()+'_max']=1. if net(1.,j)>=0 else brentq(lambda z:net(z,j),opt,1.)
    return plans


@njit(cache=True)
def seed_once(seed,p,T,horizon=168,n=N,a=OWN,b=B,ledger=0,reveal=0.,alarm=0):
    # Date 0: special offers to one occupation, usual direct satisfaction for
    # others. Every other member uses only the ordinary accuracy ledger. At
    # date 1 even the first occupation reverts to this ledger.
    np.random.seed(seed)
    q=np.zeros(3)
    z=np.zeros(3)
    score=np.zeros(3)
    prev=np.zeros(3,dtype=np.int32)
    prev[1:]=int(n*a+.5)
    receipt=np.empty((horizon,3,7))
    for t in range(horizon):
        for i in range(3):
            x=q[i]*b+(a if i>0 and t<T else 0.)
            if t==0 and i==0:x=p
            score[i]=min(1.,max(0.,x))
            z[i]=np.random.binomial(n,score[i])/n
        for i in range(3):
            s=z[(i+1)%3]*z[(i+2)%3]
            receipt[t,i,0]=z[i]
            receipt[t,i,1]=s
            receipt[t,i,2]=q[i]
            receipt[t,i,3]=score[i]
            receipt[t,i,4]=b*s*prev[i]/n
            receipt[t,i,5]=.5*score[i]*score[i]
            m=prev[i]
            if t==0 and i==0 and ledger:m=ledger
            if m:
                data=np.random.binomial(m,s)/m
                q[i]=.5*(q[i]+data)
            if t==0 and i==0 and reveal>0.:
                q[0]=reveal
            if t==0 and alarm>0 and i>0:
                q[i]=.5*s
            receipt[t,i,6]=q[i]
            prev[i]=int(z[i]*n+.5)
    return receipt


def outcome(z):
    material=z[1:,:,4]-z[:-1,:,5]
    lock=(z[-1,:,0].min()==1.) and (z[-1,:,6].min()*B>=1.)
    ready=np.where(z[:,:,0].min(axis=1)==1.)[0]
    return dict(final=z[-1,:,0].mean(),live=float(lock),
                first=material[0,0],next=z[1,0,1]*B,
                pair=z[0,1:,4].sum(),self_join=z[1,0,0],
                elders=z[1,0,4],buy=z[0,0,0],
                early=material[:24].sum(axis=0).mean(),
                total=material.sum(axis=0).mean(),
                trough=material.sum(axis=1).cumsum().min()/3.,
                age=ready[0] if len(ready) else len(z))
