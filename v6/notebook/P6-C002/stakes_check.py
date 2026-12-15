"""Check actual conditional cash flows for the responsibility theorem."""
from itertools import product
import numpy as np


def factor(n,t,share):
    bias=abs(2*t-1)
    return n*share*(1-bias)+min(1,n*share*bias/(n-1))


def gross(n,x,u,p):
    # columns are conditions, paired by distinction
    partner=np.stack((u==1,u==-1),axis=1).reshape(-1)
    source=np.stack((x==1,x==-1),axis=2).reshape(len(x),-1)
    pay=source*partner
    # Cash with all originals. Without inspection choose safety on a tie.
    def premium(y):
        return np.maximum(y,.5).mean(-1)-np.maximum(y.mean(-1),.5)
    bids=premium(pay)
    full=(2*bids**2)@p
    byprice=2*(bids@p)**2
    act=2*premium(p@pay)**2
    return full-byprice,full-act


def direct(n,x,u,p,t,s):
    a,b=gross(n,x,u,p)
    c,d=gross(n,x,-u,p)
    return t*((1-s)*a+s*b)+(1-t)*((1-s)*c+s*d)


def run():
    rng=np.random.default_rng(76831)
    errors=[]
    margins=[]
    tests=0
    for n in range(2,10):
        x=np.array(list(product([1,-1],repeat=n)))
        u=rng.choice([-1,1],n)
        k=np.sum(x==u,axis=1)
        for t in (0,.125,.37,.5,.75,.95,.999,1):
            for s in (0,.001,.25,.5,(n-1)/n,.9,.99,1):
                limit=factor(n,t,s)
                for j in range(7):
                    if j==0:
                        r=1 if abs(2*t-1)*s*n<=n-1 else .001
                        m=k if t>=.5 else n-k
                        p=(m==1)*(r/n)+(m==0)*(1-r)
                    else:
                        p=rng.dirichlet(np.full(len(k),.009 if j==1 else 1.))
                    q=np.mean((p@x)**2)
                    lhs=32*n*direct(n,x,u,p,t,s)
                    margins.append(lhs-limit*(1-q))
                    tests+=1
                    if j==0:
                        # Evaluate the exact approach to the sharp factor
                        # along the family with at most one match.
                        exact=s*n*(1-abs(2*t-1))+(1-r+s*abs(2*t-1)*r)/(1-r/n)
                        errors.append(abs(lhs/(1-q)-exact))
                        if r==1:
                            errors.append(abs(exact-limit))
                    if j==2:
                        S=k@p
                        A=np.maximum(2*(p@(x==u))-1,0).sum()
                        v=((k-S)**2)@p
                        bp,ba=gross(n,x,u,p)
                        errors.extend([abs(8*n*n*bp-v),abs(8*n*n*ba-(v+S*S-A*A))])
        # Nonuniform centered clientele consisting of opposite pairs.
        p=rng.dirichlet(np.ones(len(x)))
        for _ in range(12):
            us=rng.choice([-1,1],(6,n))
            w=rng.dirichlet(np.ones(len(us)))
            per=np.array([gross(n,x,a,p) for a in np.vstack((us,-us))])
            buy,act=np.tile(w/2,2)@per
            errors.append(abs(32*(act-buy)-(1-np.mean(abs(p@x))**2)))
    print('cash cases',tests,'minimum slack',min(margins),'maximum error',max(errors))
    assert min(margins)>-1e-11 and max(errors)<1e-8


if __name__=='__main__':
    run()
