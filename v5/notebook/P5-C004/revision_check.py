"""Check smooth control equation, moment filter, dual formula and a price table."""
import numpy as np
from scipy.special import betainc, betaln, logsumexp
from scipy.integrate import quad
from scipy.optimize import brentq
from revision import Curve, T, CUT, LO, HI, trajectory, active, CASES, world


def exact(n,x):
    def logint(a,b):
        return betaln(a,b)+np.log(betainc(a,b,HI)-betainc(a,b,LO))
    return np.exp(logint(x+2,n-x+1)-logint(x+1,n-x+1))


def tests():
    worst = 0
    c = Curve(.01,0.)
    for j,p in enumerate([LO,.054,.125,.3,.442,.449,HI]):
        seed = j+401
        estimates = trajectory(p,seed)
        answers = np.cumsum(np.random.RandomState(seed).random_sample(T)<p)
        for n in np.unique(np.geomspace(1,T,220).astype(int)):
            m = exact(n,answers[n-1])
            worst = max(worst,abs(estimates[n]-m))
        # Same sampled uniforms, evaluate in a separate job-by-job loop.
        r = np.random.RandomState(seed+2000)
        next_at = None
        rows = np.zeros((2,3))
        count = 0
        q = estimates[0]
        for t in range(T):
            job = int(t>=CUT)
            if next_at is None:
                now = estimates[count]
                threshold = np.interp(now,c.p,c.boundary)
                if abs(q-now)>=threshold*np.sqrt(now*(1-now)/(count+1)):
                    q = now
                    rows[job,1]+=1
                next_at = t+int(np.log1p(-r.rand())/np.log1p(-2*q))
            rows[job,0]+=(q-p)**2
            if t==next_at:
                count+=1
                rows[job,2]+=1
                next_at=None
        result = active(p,estimates,0,c.boundary,c.common,c.a,seed+2000)
        assert np.allclose(rows,result,atol=1.e-8)
    print('posterior error',worst)
    assert worst<2.e-8
    for k,a in CASES:
        c = Curve(k,a)
        for p in np.linspace(LO,HI,11):
            h = world(p,a)
            D = lambda b:quad(lambda x:np.exp(.5*(x*x-b*b)),0,b)[0]
            F = lambda b:2*quad(D,0,b)[0]
            b = brentq(lambda z:(z/D(z))*F(z)-z*z-k/h,.01,4)
            price,count = c.evaluate(h)
            assert abs(price-h*b/D(b))<1.e-7
            assert abs(count*F(b)-1)<1.e-6
            # The potential has its maximum at b, and the dual derivative
            # equals the count, regardless of the free-check fraction.
            assert np.max(price*c.F-h*c.b**2)<=k+1.e-7
            eps = k*1.e-3
            def perturbed(d):
                return h*np.interp(d/h,c.price,c.L)
            assert abs((perturbed(k+eps)-perturbed(k-eps))/(2*eps*count)-1)<5.e-4
    print("threshold and perturbation checks passed")


if __name__=='__main__':
    tests()
