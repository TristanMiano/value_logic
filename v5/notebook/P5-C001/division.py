"""P5-C001. Check the value of decisions at the two sides of a trade."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def exact():
    l = [F(13,20), F(3,4)]*2
    z = [1, 1, -1, -1]
    rho = F(1,8)
    V, P, R = [], [], []
    for i, j, sign in product(range(4), range(4), (-1, 1)):
        q = l[i]*l[j]
        k = rho*q*z[i]*z[j]
        v = q-sign*k
        price = q*(1-rho*rho)/2
        refusal = (1+sign*rho*z[i]*z[j])/2
        assert price/v == refusal and price/refusal == v
        V.append(v)
        P.append(price)
        R.append(refusal)
    mean = lambda a: sum(a)/len(V)
    p0 = 1/(2*mean(1/v for v in V))
    J = mean(V)/4-p0/2
    S = mean((p-p0)**2/v for p, v in zip(P,V))
    B = mean(v*(r-F(1,2))**2/2 for v, r in zip(V,R))
    assert J == S+2*B
    print("J", J, float(J), "seller", S/J, float(S/J), "buyer", 2*B/J)


def check_joint(v, w, rng):
    def avg(x):
        return (x*w).sum()
    def bill(p):
        return avg(p*(1-p/v))
    def earn(r, p):
        return avg(v*(1-r*r)/2-p*(1-r))
    p0 = .5/avg(1/v)
    p = .5*w.sum(0)/(w/v).sum(0)
    r = p/v
    J = bill(v/2)-bill(p0)
    S = bill(p)-bill(p0)
    B = earn(r,p)-earn(.5,p)
    assert abs(S+2*B-J) < 1e-12
    assert abs(S-avg((p-p0)**2/v)) < 1e-12
    a, b = v.min(), v.max()
    new = np.clip(p+rng.normal(0, .005, p.shape), a/2, b/2)
    ideal = new/v
    test = np.clip(ideal+rng.normal(0,.005,w.shape), 0, 1)
    # With a small probability reverse the cutoff decisions entirely.
    wrong = rng.uniform(0, 3e-4)
    refusal = test*(1-wrong)+(1-test)*wrong
    actual = (1-2*wrong)*earn(test,new)+wrong*earn(0.,new)
    error = earn(ideal,new)-actual
    eta = bill(p)-bill(new)
    assert error > -1e-14 and eta >= -1e-14
    bound = np.sqrt(max(eta,0))+1e-11
    assert abs(np.sqrt(avg((new-p0)**2/v))-np.sqrt(max(S,0))) <= bound
    assert abs(np.sqrt(avg(v*(refusal-.5)**2))-np.sqrt(max(2*B,0))) <= (
        bound+np.sqrt(2*max(error,0)))
    estimate = new/np.clip(refusal,new/b,new/a)
    assert avg((estimate-v)**2) <= 8*b**4*error/a**3+1e-12
    return S


def noisy():
    rng = np.random.default_rng(5001)
    for _ in range(1024):
        v = rng.uniform(.35,.65,(12,1))
        w = rng.dirichlet(np.ones(72)).reshape(12,3,2)
        low = check_joint(v, w.sum(2), rng)
        high = check_joint(v, w.reshape(12,6), rng)
        assert low <= high+1e-12
    print("1024 noisy tags and nested refinements checked")


if __name__ == "__main__":
    exact()
    noisy()
