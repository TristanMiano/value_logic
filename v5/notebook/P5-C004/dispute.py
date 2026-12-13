"""Check the exceptional signs and associated eigenvalue tails of T204."""
from math import pi
import numpy as np
from scipy.special import ndtr


def check(q, rng):
    t = pi/(32*q)
    a, b = np.cos(t), np.sin(t)
    n = 16*q*4
    J = np.eye(4).repeat(16*q,axis=0)
    V = np.column_stack([J*a,np.eye(n)*b])
    tau = np.linalg.eigvalsh(V@V.T/n)[:n//2].sum()
    assert abs(tau-b*b/2)<1e-13
    times = 500
    for g in [64,2048]:
        # Exact conditional number of exceptions without sampling every sign.
        p = ndtr(-a*abs(rng.normal(size=(times,g)))/b)
        count = rng.binomial(16*q,p).sum(1)
        print("q",q,"g",g,"mean exceptions/group",round(count.mean()/g,4),
              "over budget",np.sum(count>g),"/",times,"tail",round(tau,7))
    z = rng.normal(size=(1000,V.shape[1]))
    signs = z@V.T>=0
    error = (signs!=(z[:,:4]@J.T>=0)).sum(1)
    assert (np.diff(signs,axis=1).sum(1)<=3+2*error).all()


if __name__ == '__main__':
    rng = np.random.default_rng(91119)
    for q in (1,4,16):
        check(q,rng)
