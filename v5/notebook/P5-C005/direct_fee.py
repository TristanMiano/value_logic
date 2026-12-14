"""Replay limiting signals at fresh fees without the integrated formulas."""
from math import sqrt
from fractions import Fraction
from scipy.integrate import quad_vec
import numpy as np

from known_fee import values


def simulate(q, h, z):
    a = (3*z-1)/2
    p = (z+1)/4

    def at(v):
        fee = (1+v)/4
        lo = max(0,1-2*sqrt(h*(1-v)))
        hi = min(1,2*sqrt(h*max(0,v)))
        r = (3*min(q,lo)-1)/2
        c = (3*max(q,hi)-1)/2
        # First component is paid normalized surplus. Second is named prediction.
        reverse = np.array([a*a-36*(p-min(p,fee)), 2*a*r-r*r])
        check = np.array([a*a-36*(fee-min(p,fee)), 2*a*c-c*c])
        if q <= lo:
            w = 1.
        elif q >= hi:
            w = 0.
        else:
            w = (hi-q)/(hi-lo) * (lo/q if z else (1-lo)/(1-q))
        joint = (w*reverse+(1-w)*check)
        worst = min(check[1]-h*(check[0]-.5), reverse[1]-h*(reverse[0]-.5))
        return np.array([*joint, worst])/2

    points = [0, q*q/(4*h), 1/(4*h), 1-1/(4*h), 1-(1-q)**2/(4*h)]
    return quad_vec(at, -1, 1, points=points, epsabs=1e-12, epsrel=1e-12)[0]


for p, t in [(".428752663786",".750412949853"),(".1","1.2"),(".8",".5"),(".4","4")]:
    q, h = float(p), float(t)
    yes, no = simulate(q,h,1), simulate(q,h,0)
    target = [float(x) for x in values(Fraction(p), Fraction(t))]
    joint = q*yes + (1-q)*no
    val = [*joint[:2], min(yes[2],no[2])]
    assert np.max(np.abs(np.array(val)-target)) < 2e-11
    print(q, h, *val)
