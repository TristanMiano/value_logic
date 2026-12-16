"""Effective role uncertainty. Quantities in bits and dollars."""
import numpy as np
from scipy.special import xlogy


def tilt(m):
    if m==1:
        return np.array([1.,0,0]),np.inf
    ratio=(m+np.sqrt(4-3*m*m))/(2*(1-m))
    x=np.array([ratio,1,1/ratio])
    return x/x.sum(),np.log(ratio)


def cost(m):
    x,t=tilt(m)
    info=xlogy(x,3*x).sum()/np.log(2)
    assert abs(x[0]-x[2]-m)<1e-10
    if m<1:
        assert abs(info*np.log(2)-m*t+np.log((1+2*np.cosh(t))/3))<1e-10
    return info


def check():
    for m in [0,.1,.25,.5,.75,.9,1]:
        print(m,round(cost(m),6),.2*m,round(.2*m*m,6))
    for x in np.random.default_rng(53).dirichlet([.5,.5,.5],300):
        assert xlogy(x,3*x).sum()/np.log(2)+1e-10>=cost(abs(x[0]-x[2]))
    print('Entropy, endpoint and channel comparisons passed.')


if __name__=='__main__':
    check()
