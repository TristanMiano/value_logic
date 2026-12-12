"""Hybrid rival: full efficient fee logs + sequential coverage checks."""
import numpy as np
from scipy.special import ndtri, owens_t
from sympy import Poly, symbols, oo, Rational
from sale import Q, N, VALUE


def affinity():
    M=2**20
    u=(np.arange(M)+.5)/M
    x=(1-Q[0])*u*(1-u)+2*Q[0]*owens_t(ndtri(u),1/np.sqrt(3))
    y=(1-Q[1])*u*(1-u)
    assert np.all(x>=0) and np.all(y>=0)
    z=np.sqrt((u-x)*(u-y))+np.sqrt((1-u-x)*(1-u-y))+2*np.sqrt(x*y)
    print("midpoint affinity, variation allowance",z.mean(),16/M)
    assert z.mean()-16/M>.99989


def certificate():
    z=symbols("z")
    for k in range(8):
        # Odds p/(1-p)=z^2. Clear the positive denominators.
        poly=Poly(4*VALUE*z*z + (1+2**k*z*z)*(
            400*(k*z*z+2*(1-Rational(1,2**k)))+200*(1+z*z)-3520*z),z)
        assert poly.count_roots(0,oo)==0 and poly.eval(0)>0
    assert (400*8+200)*(800*(1-Rational(1,2**8))+200)>1760**2
    print("bound for sequential checks and full logs",VALUE+200-1760*.99989**N)


if __name__=="__main__":
    affinity()
    certificate()
