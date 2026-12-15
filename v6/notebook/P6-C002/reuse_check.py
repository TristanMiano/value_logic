"""Independent finite tests for the adaptive settlement and teaching claims."""
import numpy as np
from itertools import product,combinations_with_replacement
from functools import lru_cache
from scipy.optimize import linprog


def counts(k,m):
    for picks in combinations_with_replacement(range(k),m):
        yield tuple(int(x) for x in np.bincount(picks,minlength=k))


def value(signed,q,steps):
    # Exact best over the full adaptive test tree. The signed weights already
    # include the state mass and can model arbitrary disagreements.
    k=q.shape[1]

    @lru_cache(None)
    def dp(yes,no):
        if sum(yes)+sum(no)==steps:
            prob=np.prod(q**yes*(1-q)**no,axis=1)
            return abs(signed@prob)*.5
        add=lambda t,j:t[:j]+(t[j]+1,)+t[j+1:]
        return max(dp(add(yes,j),no)+dp(yes,add(no,j)) for j in range(k))
    return dp((0,)*k,(0,)*k)


def cheb(alpha):
    assert min(alpha)>0
    ind=np.array(list(product(*(range(j+1) for j in alpha))))
    wt=np.where((ind==0)|(ind==alpha),.5,1.)/alpha
    q=(1+np.cos(np.pi*ind/alpha))/2
    sig=(-1.)**ind.sum(1)
    prob=wt.prod(1)
    assert abs(sig@prob)<1.e-14
    return q,prob,sig


def lp(q,alpha):
    # Optimize over two mixtures with all lower moments matching on this
    # support. Treat the primal distributions as free. No cosine weights used.
    n,k=q.shape
    terms=np.array([np.prod(q**ex,axis=1) for r in range(1,sum(alpha))
                    for ex in counts(k,r)]).reshape(-1,n)
    mass=np.kron(np.eye(2),np.ones((1,n)))
    C=np.vstack([mass,np.column_stack([terms,-terms])])
    tgt=np.prod(q**alpha,axis=1)
    sol=linprog(np.r_[-tgt,tgt],A_eq=C,b_eq=np.r_[1.,1.,np.zeros(len(terms))],
                bounds=(0,None),method='highs')
    assert sol.success
    return -(2**(sum(alpha)-1))*sol.fun


def sharp():
    n=0
    rng=np.random.default_rng(740)
    worst=0.
    for m in range(1,7):
        for b in range(1,min(4,m)+1):
            for a in counts(b,m):
                if min(a)==0 or sorted(a)!=list(a):
                    continue
                q,p,z=cheb(a)
                # Contributions for two state values are equal by symmetry.
                prev=2*value(p*z,q,m-1)
                now=2*value(p*z,q,m)
                assert prev<1.e-11
                assert abs(now-2.**(b-m))<1.e-11
                support=np.vstack([q,rng.random((30,b))])
                best=lp(support,a)
                worst=max(worst,abs(best-now))
                assert abs(best-now)<1.e-7
                n+=1
    print(n,'cosine tests with adaptive optimization and LP, maximum residual',worst)


def pricing():
    # Use exact quadrature on a finite grid of uniform angles at midpoints.
    # Test against random fully adaptive buyers and truth tables.
    rng=np.random.default_rng(773)
    n=0
    for k,m in [(1,4),(2,3),(3,3),(4,3),(2,4)]:
        ang=np.array(list(product((np.arange(m+1)+.5)*np.pi/(m+1),repeat=k)))
        q=.5+.5*np.cos(ang)
        alphas=list(counts(k,m))
        signed=np.array([np.prod(np.cos(ang*e),axis=1) for e in alphas])/len(q)
        # For one state: candidate conditional minus old conditional. Opposite
        # state has the negative difference, so averaging leaves the same TV.
        A=2.**(-m-1)
        for d in signed:
            assert value(d,q,m-1)<1.e-12
            assert abs(value(d,q,m)-A)<1.e-12
        gaps=np.array([signed@np.prod((2*q-1)**e,axis=1)/2
                       for e in alphas])
        assert np.allclose(gaps,np.eye(len(alphas))*A,atol=1.e-12,rtol=0)
        bids=np.array([signed@np.prod(q**e,axis=1) for e in alphas])
        assert np.allclose(bids*2**(m-1),gaps)
        assert np.allclose(.5*np.mean(gaps**2,axis=0)/A**2,.5/len(alphas))
        for _ in range(80):
            # A next type at each internal node and a unit-bounded payment at
            # each outcome path. Compute exact probability under every profile.
            test=rng.integers(k,size=(2**m-1))
            pay=rng.random(2**m)
            g=np.zeros(len(q))
            b=np.zeros(len(alphas))
            for j,steps in enumerate(product([0,1],repeat=m)):
                node=0
                prob=np.ones(len(q))
                e=np.zeros(k,dtype=int)
                for bit in steps:
                    t=test[node]
                    node=2*node+1+bit
                    prob*=q[:,t] if bit else 1-q[:,t]
                    e[t]+=1
                g+=prob*pay[j]
                b[alphas.index(tuple(e))]+=(-1)**(m-sum(steps))*pay[j]*2**(1-m)
            assert abs(b).sum()<=1+1.e-12
            assert np.allclose(signed@g,A*b,atol=1.e-12,rtol=0)
            n+=1
    print(n,'adaptive payment trees, quadrature and parity/AND differences')


def noisy():
    rng=np.random.default_rng(475)
    for _ in range(125):
        m=rng.integers(2,6)
        b=rng.integers(1,min(m,3)+1)
        e=(1,)*(b-1)+(m-b+1,)
        q,p,z=cheb(e)
        joints=np.array([np.stack([p*(s*z==1),p*(s*z==-1)]) for s in (-1,1)])
        noise=rng.dirichlet(np.ones(2*len(q)),size=2).reshape(joints.shape)
        w=10.**rng.uniform(-7,-1)
        # Joints indexed first by stored sign, then by source.
        noise=noise.transpose(1,0,2)
        j=(1-w)*joints+w*noise
        diffs=j[:,0,:]-j[:,1,:]
        a=sum(value(d,q,m) for d in diffs)
        prev=sum(value(d,q,m-1) for d in diffs)
        assert a<=2.**(b-m)+(2.**m+2.**(m-1)-2)*prev+1.e-11
    print('125 perturbed populations with unequal state mass')


if __name__=='__main__':
    sharp()
    pricing()
    noisy()
