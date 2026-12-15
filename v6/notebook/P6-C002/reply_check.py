"""Independent optimization checks for Results 104–106."""
from itertools import product, combinations
import numpy as np
from scipy.optimize import linprog


def solve(v, eps):
    # Adversary minimizes performance of a reader who sees the actual policy.
    # Minimax gives the same value for an unknown fixed policy and mixed reader.
    n=len(v)
    dx=np.diff(np.eye(n),axis=0)
    lhs=np.block([[dx,-np.eye(n-1)],[-dx,-np.eye(n-1)]])
    cost=np.r_[-v,np.zeros(n-1)]
    rhs=np.r_[np.zeros(2*n-2),eps*n-np.maximum(v,0).sum()]
    lp=linprog(np.r_[np.zeros(n),np.ones(n-1)],A_ub=np.vstack((lhs,cost)),b_ub=rhs,
               bounds=(0,1),method="highs")
    assert lp.success
    return lp.fun,lp.x[:n]


def grid(v,eta,b):
    """All finite policies and every vertex of the allowed error polytope."""
    n=len(v)
    s=int(np.floor(n*eta))
    rem=n*eta-s
    f=np.array(v>0,dtype=float)
    replies=[]
    for subset in combinations(range(n),s):
        p=f.copy()
        p[list(subset)]=1-p[list(subset)]
        for j in range(n):
            if j in subset: continue
            pp=p.copy()
            pp[j]+=rem*(1-2*pp[j])
            replies.append(pp)
    dz=np.diff(np.array(replies),axis=1)
    # All q, including rules ignoring the answer when neither side pays.
    # Chunking avoids dependence on a large matrix allocation.
    best=-np.inf
    from itertools import batched
    for seq in batched(product(range(-b,b+1),repeat=n-1),4096):
        vals=(np.array(seq)@dz.T).min(axis=1)/b
        best=max(best,vals.max())
    return best


def formula(k,l,eta,b):
    a,r=divmod(b,l)
    ns=2*k*l*eta
    return max(k*a*l/b*(1-2*eta),k-(a*ns+min(ns,2*k*r))/b)


def wave(k,l):
    coord=np.arange(2*k*l+1,dtype=float)/(2*k*l)
    z=np.abs(coord-.5/k)
    for _ in range(k.bit_length()-1):
        z=1.-np.abs(2*z-1.)
    return (1.-2*z)[1:-1]


def check():
    nr=0
    eta=.19
    for k,l in [(1,5),(2,3),(3,2),(4,2)]:
        n=2*k*l
        assays=[]
        for s in combinations(range(1,n),k):
            f=np.zeros(n)
            for j in s: f[j:]=1.-f[j:]
            adv=2*f-1
            val,reply=solve(adv,eta)
            if val>k*(1-2*eta)-1.e-8: assays.append(s)
            nr+=1
        assert assays==[tuple(range(l,n,2*l))],assays
    print(nr,'LPs, unique optimal switch set in all four families')
    nr=0
    for k,l,bmax in [(1,2,6),(1,3,5),(1,4,2),(2,2,2),(2,1,4),(3,1,3)]:
        n=2*k*l
        v=2*((np.arange(n)+l)//(2*l)%2)-1
        for eta in [.03,.16666,.23,.4,.5]:
            for b in range(1,bmax+1):
                val=grid(v,eta,b)
                assert abs(val-formula(k,l,eta,b))<1.e-8,(k,l,b,eta,val)
                nr+=1
    print(nr,'finite policy optima and all relevant adversarial vertices')
    for k in [1,2,4,8,16,32]:
        for l in [1,2,3,8,22]:
            n=2*k*l
            sigma=2*((np.arange(n)+l)//(2*l)%2)-1
            q=wave(k,l)
            assert np.allclose(np.diff(np.r_[0,q,0]),-sigma/l)
            for eta in [.01,.08,.23,.49,.55]:
                val,p=solve(sigma/k**2,eta/k**2)
                assert np.isclose(val,k*max(1.-2*eta,0.))
                if eta<=.5: assert np.isclose(q@np.diff(p),val)
    print('30 waves, 150 margin LPs')
    rng=np.random.default_rng(21938)
    for _ in range(100):
        n=rng.integers(3,44)
        v=rng.normal(size=n)
        v/=np.abs(np.diff(v)).sum()
        eps=rng.uniform(.0001,.05)
        val,p=solve(v,eps)
        candidate=np.clip(.5+v/(16*eps),0,1)
        assert np.max((v>0)*v-v*candidate)<=eps+1.e-9
        upper=np.abs(np.diff(candidate)).sum()
        assert val<=upper+1.e-8 and upper<=1/(16*eps)+1.e-8
    print('100 variable-magnitude checks')


if __name__=='__main__':
    check()
