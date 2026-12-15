"""Compare with direct fee integration and the Bayes choice at each fee."""
from tariffs import delayed,old_oracle,CAP,ndtr,np
from scipy.integrate import quad


def direct(a,b,d,s):
    # If one true premium is above the fee and the other below, the optimal
    # purchase halfspace has a different offset at each fee.
    a,b=min(a,b),max(a,b)
    def payoff(f):
        if f<=a:
            return .5*(a+b)-f
        if f>=b:
            return 0
        if not d:
            return max(0.,.5*(a+b)-f)
        t=d/s
        at=np.log((f-a)/(b-f))/t
        return .5*((a-f)*ndtr(-t/2-at)+(b-f)*ndtr(t/2-at))
    return quad(payoff,0,CAP,points=[a,b,(a+b)/2],epsabs=1e-13,epsrel=1e-12)[0]/CAP


def verify():
    rng=np.random.default_rng(4405)
    count=0
    over=0
    discrepancy=0
    for gap in [0,1e-5,.01,.3,1,1.5,3,5,10,20,100]:
        for i in range(45):
            s=rng.uniform(.002,.02)
            d=s*gap
            a,b=rng.uniform(0,.18,2)
            if i%3==0:
                a=0.
            if i%7==0:
                b=a
            lo,hi=old_oracle(np.array([d]),np.array([[a]]),np.array([[b]]),s)
            true=direct(a,b,d,s)
            over=max(over,true-hi,lo-true)
            fare=quad(lambda f:(b-f)*ndtr((a-f)/s),0,CAP,epsabs=1e-13)[0]/CAP
            discrepancy=max(discrepancy,abs(delayed(np.array(a),np.array(b),s)-fare))
            count+=1
    assert max(over,discrepancy)<1e-9
    print(count,over,discrepancy)
    # Tight pointwise check of the pricing Lipschitz constant on random profiles.
    x,y=rng.random((2,12000,2))
    r=rng.random((12000,2))
    t=rng.random((12000,1))
    def formula(a):
        z=a*r
        price=np.maximum(0,z-t).mean(1)-np.maximum(0,(z-t).mean(1))
        closed=.5*np.maximum(0,np.minimum(z.max(1)-t[:,0],t[:,0]-z.min(1)))
        assert np.max(abs(price-closed))<1e-14
        return price
    assert np.max(abs(formula(x)-formula(y))-.5*np.max(abs((x-y)*r),1))<1e-14


if __name__=='__main__':
    verify()
