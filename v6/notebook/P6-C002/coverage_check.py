"""LP tests for Results 112–120 without invoking a prescribed buyer policy."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog


def menu(nu,tau,gamma):
    # Rows are the uninformed option and 2n bets. Columns are realized cases.
    n=len(nu)
    payments=min(nu)*np.vstack([np.zeros((1,n)),
              tau*(1.-np.eye(n)/nu),gamma-np.eye(n)/nu])
    return payments*nu


def envelope(b,eps,offers):
    # x_i is the conditional probability of reply 1 on case i,
    # x_{n+a} is the best downstream payoff on reply a before seeing the reply.
    # Minimize over the old reply laws without specifying a receiver strategy.
    n,m=len(b),len(offers)
    cost=np.r_[np.zeros(n),1,1]
    lhs=np.vstack([np.c_[-offers,-np.ones(m),np.zeros(m)],
                   np.c_[offers,np.zeros(m),-np.ones(m)],np.r_[-b,0,0]])
    rhs=np.r_[-offers.sum(1),np.zeros(m),eps-np.maximum(b,0).sum()]
    sol=linprog(cost,A_ub=lhs,b_ub=rhs,bounds=[(0,1)]*n+[(None,None)]*2,
                method="highs")
    assert sol.success
    mix=-sol.ineqlin.marginals[:2*m].reshape(2,m)
    assert np.allclose(mix.sum(1),1)
    return sol.fun,sol.x[:n],mix


def coverage(W,D,offers):
    # Min over all H witness cells separately for both messages
    # with no access to the earlier costs or regret bound.
    n=len(D[0])
    old=np.repeat(offers,len(offers),axis=0)
    new=np.tile(offers,(len(offers),1))
    gains=new-old
    upper=W-old.sum(1)
    eq=np.array([D[1]-D[0]])
    value=np.array([W-sum(D[0])])
    minimum=1.
    for i in range(n):
        for sign in [-1,1]:
            obj=np.eye(n)[i]*sign
            lp=linprog(obj,A_ub=gains,b_ub=upper,A_eq=eq,b_eq=value,
                       bounds=(0.,1.),method="highs")
            assert lp.success,lp.message
            minimum=min(minimum,lp.fun+int(sign==-1))
    return minimum


def model(b,nu,eps,tau,gamma):
    """Explicit price and required policy from Results 118–119."""
    n=len(b)
    a=np.maximum(b,0.).sum()
    B=np.maximum(-b,0.).sum()
    assert a<=B+1.e-10
    kappa=(gamma-tau)/(1-tau)
    tmp=(1-kappa)*b+kappa*(a-B)*nu
    T=np.maximum(tmp,0).sum()
    U=np.maximum(-tmp,0).sum()
    p=tau*(B-a)/((1-tau)*T)
    s=np.maximum(tmp,0.)/T
    t=np.maximum(-tmp,0.)/U
    market=min(nu)*tau*(1-kappa)*(a-eps)/T
    mix=np.zeros((2,1+2*n))
    mix[0,1:1+n]=s
    mix[1,1:1+n]=(1-p)*t
    mix[1,1+n:]=p*t
    r=(a-eps)/T
    state=r*(tmp>0).astype(float)
    x=(1-kappa)*state+kappa*(nu@state)
    return market,mix,x


def check():
    rng=np.random.default_rng(7189)
    maxima=np.zeros(5)
    cases=0
    for n in range(2,10):
        for j in range(32):
            mu=rng.uniform(.2,1.,n)
            mu/=mu.sum()
            nu=rng.uniform(.2,1.,n)
            nu/=nu.sum()
            k=rng.integers(1,n)
            pos=rng.uniform(.2,1.,k)
            neg=rng.uniform(.2,1.,n-k)
            a=1.
            B=rng.choice([1.,1.05,2.,5.,10.])
            b=np.r_[pos/sum(pos),-neg/sum(neg)*B]
            rng.shuffle(b)
            eps=rng.uniform(.15,.94)
            gamma=eps/(2*(a+B))
            tau=gamma*.5
            offers=menu(nu,tau,gamma)
            W,p,pi=envelope(b,eps,offers)
            w,policy,x=model(b,nu,eps,tau,gamma)
            val=(offers@(1-x)).max()+(offers@x).max()
            assert min(x)>0 and max(x)<1
            assert np.isclose(b@x,a-eps)
            D=pi@offers
            div=D[1]-D[0]
            inferred=eps*div/(D.max(axis=0).sum()-W)
            assert abs(pi[:,0]).max()<1.e-7
            assert np.allclose(policy[0],pi[0],atol=1.e-6)
            rec=lambda v: tau*v[:n]+v[n:]
            assert np.allclose(rec(policy[1,1:]),rec(pi[1,1:]),atol=1.e-6)
            # Verify the performance on an unrelated action change.
            extra=rng.normal(size=n)*5
            cost=np.sum(np.abs(b+mu*extra)*((inferred+mu*extra>=0)!=(b+mu*extra>=0)))
            # Every policy law has an affine payoff, including unaudited ones.
            pp=rng.random(n)
            actual=D[0]@(1-pp)+D[1]@pp
            affine=W+(D.max(axis=0).sum()-W)/eps*(eps-a+b@pp)
            maxima=np.maximum(maxima,[abs(W-w),abs(val-W),abs(affine-actual),
                                       np.max(abs(inferred-b)/mu),cost])
            if j%8==0:
                hmin=coverage(W,D,offers)
                assert hmin+1.e-7>=(gamma-tau)/(1-tau)*W/2
                cases+=1
    assert max(maxima)<1.e-6
    print('256 games. Max errors W, value, affine identity, gaps, new loss',maxima)
    print(cases,'observable tests for full coverage')
    # Same observable H supports a boundary supplier and an interior one.
    bets=np.eye(2)/2
    W,p,pi=envelope(np.array([-.8,.5]),.1,bets)
    assert abs(coverage(W,pi@bets,bets))<1.e-9
    for b in [-.5,-.8,-37]:
        w,p,r=envelope(np.array([b,.5]),.1,bets)
        assert np.isclose(w,W) and np.allclose(r,pi)
    print('different earlier losses, same price and response',W-.5,pi.tolist())


def example():
    a,B,e,t,g=F(2,3),F(1),F(1,3),F(1,16),F(1,8)
    alpha=F(1,3)
    k=(g-t)/(1-t)
    T=(1-k)*a+k*(a-B)*2*alpha
    h=t*(B-a)/((1-t)*T)
    price=alpha*t*(1-k)*(a-e)/T
    reward=lambda i,j,f: alpha*(g if f else t)-int(i==j)*(1 if f else t)
    d0=[(reward(i,1,0)+reward(i,2,0))*alpha/2 for i in range(3)]
    d1=[alpha*((1-h)*reward(i,0,0)+h*reward(i,0,1)) for i in range(3)]
    scale=(sum(map(max,d0,d1))-price)/e
    assert [(v-u)/scale/alpha for u,v in zip(d0,d1)]==[-3,1,1]
    print('kappa, T, high share, price, conversion',k,T,h,price,scale)
    print('D no/yes',d0,d1)


if __name__=='__main__':
    example()
    check()
