"""Check the attained challenge bound by independent search and exhibit errors."""
from math import log,exp,tanh,sin,pi,atanh,e
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import minimize_scalar

def q(t):
    return 1./(1.+np.exp(np.abs(t)))

def frontier(c,d):
    T=log(1./c-1.)
    if d<=2*T:
        return c*(1-c)*tanh(d/4)
    a,b=.5-c,c-1./(1.+exp(d))
    return a*b/(a+b)

def sharp():
    n=0
    for c in (.01,.05,.17,.25,1/3,.45,.49):
        T=log(1./c-1.)
        for d in [*np.geomspace(.001,30.,50),2*T,1.997*T,2.005*T]:
            def cost(u):
                a,b=max(0.,q(u)-c),max(0.,c-q(u+d))
                return a*b/(a+b) if a+b else 0.
            sol=minimize_scalar(lambda u:-cost(u),bounds=(max(0.,T-d),T),method="bounded",
                                options={"xatol":1.e-15})
            got=max(-sol.fun,cost(0))
            assert abs(got-frontier(c,d))<1.e-9,(c,d,got,frontier(c,d))
            n+=1
    for m in (5,10):
        d=4*atanh(.001/(.25*.75))
        assert abs(frontier(.25,d)-.001)<1.e-13
        print(m,"reports, TV upper",tanh((m-1)*d/2))
    print(n,"distinct gain comparisons")

def pooled(v,u,A):
    return np.logaddexp.reduce((v+u)[A])-np.logaddexp.reduce((v+u)[~A])

def challenge():
    g=np.random.default_rng(9370521)
    for k in range(2,12):
        for _ in range(50):
            v,w=g.normal(size=(2,k))
            A=np.arange(k)<g.integers(1,k)
            d=v-w
            dist,i,j=max((abs(d[i]-d[j]),i,j)
                         for i in np.flatnonzero(A) for j in np.flatnonzero(~A))
            target=.5*tanh(dist/2)
            u=np.full(k,-60.)
            u[i],u[j]=-v[i],-v[j]
            u-=u[0]
            assert abs(abs(q(pooled(v,u,A))-q(pooled(w,u,A)))-target)<1.e-10
            for r in g.normal(size=(8,k)):
                assert abs(q(pooled(v,r,A))-q(pooled(w,r,A)))<=target+1.e-12
    print("500 multicause cases with extremal and random challenges")

def boundaries():
    odds=[Q(i,j) for i in range(1,5) for j in range(1,5)]
    ns=0
    for x in set(odds):
        for y in set(odds):
            for boundary in map(Q,(2,3,Q(1,2),Q(1,3))):
                # Construct exact boundary before recoding H.
                z=[boundary/(x*y*2),boundary/(x+y)/2]
                a=[x,Q(1)]
                b=[y,x+y]
                dot=lambda v,w:sum(i*j for i,j in zip(v,w))
                h=lambda v,w:[i*j for i,j in zip(v,w)]
                assert dot(h(a,b),z)==dot(a,h(b,z))==boundary
                ns+=1
    print(ns,"rational boundary identities")

def reversals():
    rng=np.random.default_rng(636)
    c=.25
    T=log(3.)
    t=np.arange(3)*0.+.3*T
    warp=lambda a:a+T*np.sin(2*pi*a/T)/(4*pi)
    assert q(t.sum())>c>q(warp(t).sum())
    u=rng.uniform(-15,15,50000)*T
    v=rng.uniform(-15,15,len(u))*T
    assert np.all((abs(warp(u)+warp(v))<T)==(abs(u+v)<T))
    for M in [2,4,10,20,100,1000]:
        l=2.
        psi=lambda a:a+l*np.clip(a/M,-1.,1.)
        inv=lambda a:a-l*np.clip(a/(M+l),-1.,1.)
        add=lambda a,b:inv(psi(a)+psi(b))
        assert np.max(abs(q(add(u,v))-q(u+v)))<=l/(e*M)
        if M>3:
            assert q(add(add(M,M),-2*M))<c
        k=np.arange(-4*M,4*M+1)
        grid=k*T/4
        dest=grid+.1*T*(1.-abs(k)/(4*M))*np.sin(k*pi/2)
        interp=lambda a:a+np.interp(a,grid,dest-grid)
        for sign in (-1,1):
            w=sign*T-u+rng.uniform(-1.,1.,len(u))*T/M
            change=(abs(interp(u)+interp(w))<T)!=(abs(u+w)<T)
            assert np.max(abs(q(u+w)-c)*change)<=T/(24*M)
        assert 3*interp(T/4)>T
    print("two exact short decisions and three-report failure, both finite approximations checked")

if __name__=="__main__":
    sharp()
    challenge()
    boundaries()
    reversals()
