"""Numerical and exact checks of the paired-record claims and one-bit pricing."""
from fractions import Fraction as Rat
from itertools import product
from math import comb
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.stats import beta, t

import records as r


def close(a,b,atol=1e-11):
    np.testing.assert_allclose(a,b,atol=atol,rtol=0)


def psdroot(a):
    v,u=np.linalg.eigh(a)
    return (u*np.sqrt(np.maximum(0,v)))@u.T


def pair_test(pr,a,b):
    """Recover the loss with no access to labels of the underlying states."""
    n=a.shape[1]
    f=np.column_stack((a,b))
    p=pr@f
    P=(f.T*pr)@f
    K=(P-np.outer(p,p))/np.sqrt(np.outer(p,p))
    J=np.diag([1]*n+[-1]*b.shape[1])
    Q=psdroot(K)
    gap=max(0,-np.linalg.eigvalsh(Q@J@Q)[0])
    # Separately calculate the conditional-mean variances as a form over states.
    def info(channel):
        weighted=np.sqrt(pr)[:,None]*channel
        return (weighted/(pr@channel))@weighted.T
    direct=max(0,np.linalg.eigvalsh(info(b)-info(a))[-1])
    close(gap,direct,4e-8)
    v,u=np.linalg.eigh(K@J@K)
    if direct>1e-6:
        assert v[0]<0
        c=u[:,0]
        reward=c/np.sqrt(p)
        for block in (slice(None,n),slice(n,None)):
            reward[block]-=reward[block]@p[block]
        alpha=.25/np.max(np.abs(reward))
        pay=.5+2*alpha*reward
        assert 0<=pay.min()<=pay.max()<=1
        mean=f@pay/2
        bid=(f.T@(pr*mean))/p
        close(bid,.5+alpha*(K@c)/np.sqrt(p))
        def net(block):
            return np.sum((pr*mean)@f[:,block]*bid[block]
                          -.5*p[block]*bid[block]**2)
        # The predicted gain agrees with direct offer integration.
        gain=net(slice(n,None))-net(slice(None,n))
        close(2*gain,-alpha**2*v[0])
        assert gain>0
    if len(pr)==2:
        close(direct,max(0,-np.trace(K@J)))
    return gap


def clerk(sign):
    return np.stack((.5+.5*sign,.5-.5*sign),axis=1)


def spectral():
    rng=np.random.default_rng(81)
    for n in range(2,12):
        for step in range(30):
            sizes=rng.integers(2,8,size=2)
            p=rng.dirichlet(np.ones(n))
            a,b=[rng.dirichlet(np.ones(i),size=n) for i in sizes]
            pair_test(p,a,b)
    s,u=np.asarray(list(product((-1.,1.),repeat=2))).T
    p=np.full(4,.25)
    for theta in (1,.1,.01,.001):
        gap=pair_test(p,clerk(.5*s),clerk(.5*(s*np.cos(theta)+u*np.sin(theta))))
        close(gap,.25*np.sin(theta),4e-8)
    close(pair_test(p,clerk(.5*s),clerk(.25*s)),0.,4e-8)
    for ac,bc in ((.5*s,.25*u),(.5*s+.25*u,.25*s),(.5*s,.25*s+.25*u)):
        assert pair_test(p,clerk(ac),clerk(bc))>.01


def limits():
    """Three-state rate examples and exact ambiguity of raw stakes."""
    S,T=np.array([1,-1,0])*np.sqrt(1.5),np.array([1,1,-2])/np.sqrt(2)
    def report(d,x):
        g=np.resize([1.,-1.],d)
        if d%2:
            g[-1]=0
            g*=np.sqrt(d/(d-1))
        p=(1+x[:,None]*g)/d
        assert p.min()>=0
        close(p.sum(0),3/d)
        return p
    for a,b in product(range(2,7),repeat=2):
        p=report(a,.5*S)
        q0=report(b,.5*S)
        z=p.T@q0/3
        for theta in (.02,.3,1):
            q=report(b,.5*(S*np.cos(theta)+T*np.sin(theta)))
            gap=pair_test(np.full(3,1/3),p,q)
            close(gap,.25*np.sin(theta),4e-8)
            close(q0.T@q0,q.T@q)
            assert (((p.T@q/3-z)**2/z).sum()<=theta**4/40)
    A=np.full((8,2),.5)
    p=np.full(8,1/8)
    rewards=np.asarray(list(product((0.,1.),repeat=8)))
    payment=np.asarray(list(product((0.,1.),repeat=4)))
    def gain(B,r):
        return np.var((r*p)@B/(p@B),axis=1)/2
    for s,best in ((np.array([-.5,.5]*4),1/32),(np.r_[1.,-1.,np.zeros(6)],1/128)):
        B=clerk(s)
        close(B.T@B/8,[[5/16,3/16],[3/16,5/16]])
        close(pair_test(p,A,B),1/4,4e-8)
        close(gain(B,rewards).max(),best)
        close(gain(B,payment@np.column_stack((A,B)).T/2).max(),1/512)


def teacher():
    """Check laws, contract prices and the adversarial change, including scale."""
    B=12
    q=[Rat(comb(B,k),2**B) for k in range(B+1)]
    for lam in (Rat(0),Rat(1,2)):
        v=[Rat(96,100)*((1-lam)*(-1)**k+lam*(1-Rat(2*k,B))) for k in range(B+1)]
        assert sum(x*y for x,y in zip(v,q))==0
        before=np.zeros((13,13))
        after=before.copy()
        for h in (-1,1):
            f=[x*(1+h*y) for x,y in zip(q,v)]
            g=f[:]
            for k in range(4):
                g[k]-=2*q[0]*h*v[0]*comb(3,k)*(-1)**k
            assert all(x>=0 for x in g) and sum(g)==1
            assert g[0]==q[0]*(1-h*v[0])
            for power in (1,2):
                assert sum((a-b)*k**power for k,(a,b) in enumerate(zip(g,f)))==0
            assert sum(g[:6])==sum(f[:6]) and sum(g[:7])==sum(f[:7])
            before+=.5*np.outer(np.array(f,float),np.array(f,float))
            after+=.5*np.outer(np.array(f,float),np.array(g,float))
        prob=np.array(q,float)
        # Price in units of the blind value; the oracle bid is the probability
        # of a target event after the report divided by that unconditional mass.
        quotes=before[:,0]/prob/prob[0]
        inverted=after[:,0]/prob/prob[0]
        close(quotes,np.array([1+x*v[0] for x in v],float))
        close(inverted,2-quotes)
        s=r.spread(float(lam))
        assert np.allclose(s,np.array(v,float))
        x,y,_=r.trials(np.random.default_rng(448),s)
        maps=r.teach(x[:r.M],y[:r.M])
        counts=np.bincount(x[r.M:][y[r.M:]==0],minlength=B+1)
        price=r.calibrate(counts,maps)
        recorded=r.quality(maps,price,s)
        ceiling=prob@(quotes-1)**2/4
        def worth(bid,target):
            # Uniform fee in [0,2]. Conditional on accepting at bid b,
            # mean payment b/2 and acceptance probability b/2.
            return (prob@(.5*bid*(target-bid/2)) - .25)/ceiling
        for code,bid,result in zip(maps,price,recorded):
            ideal=np.array([np.average(quotes[code==j],weights=prob[code==j])
                           for j in code])
            audited=0
            for k,weight in enumerate(after[:,0]/prob[0]):
                pb=np.array([prob[code==j].sum() for j in code])
                archived=np.clip((pb+(code==code[k]))/(2*pb),0,2)
                audited+=weight*worth(archived,inverted)
            close([worth(ideal,quotes),worth(bid,quotes),prob@np.abs(bid-quotes)/2,
                   worth(bid,inverted),audited],result)
            v1=prob@code
            if 0<v1<1:
                repeat=(code@before@code-v1**2)/(v1*(1-v1))
                close(result[0],repeat/(prob@s**2))
        close(prob@np.maximum(1-quotes,0),prob@np.maximum(quotes-1,0))
        print(f"mix {float(lam):.1f}, unconditional bid {prob[0]/2:.9f}, "
              f"full report gain {prob[0]/2*ceiling:.9f}")
    close(r.repeated(1),1/(2**B-1))
    for cutoff in (0,5,6):
        print("threshold",cutoff, "ideal value for 1, 16, 256 or 4096 records",
              *(round(r.repeated(n,cutoff=cutoff),6) for n in (1,16,256,4096)))


def predictions(folder):
    with (folder/"classes.csv").open(encoding="utf8") as f:
        rows=list(csv.DictReader(f))
    assert [int(x["key"]) for x in rows]==list(range(96300,97324))
    with (folder/"predictions.csv").open(encoding="utf8") as f:
        tests=list(csv.DictReader(f))
    assert len(tests)==18
    tail=.025/18
    for row in tests:
        label=row["test"]
        x=np.array([float(r[label]) for r in rows])
        n=len(x)
        if label.startswith(("choose","find")):
            count=(x>0).sum()
            lo=0 if count==0 or label.startswith("find") else beta.ppf(tail,count,n-count+1)
            hi=1 if count==n else beta.ppf(1-tail,count+1,n-count)
        else:
            lo,hi=t.interval(1-2*tail,n-1,loc=x.mean(),scale=x.std(ddof=1)/np.sqrt(n))
        close([x.mean(),lo,hi],[float(row[k]) for k in ("mean","lo","hi")],2e-9)
        assert int(lo>float(row["lower"] or "-inf") and hi<float(row["upper"] or "inf"))==int(row["pass_all"])


if __name__=="__main__":
    spectral()
    limits()
    teacher()
    if len(sys.argv)==2:
        predictions(Path(sys.argv[1]))
    print("All requested checks passed.")
