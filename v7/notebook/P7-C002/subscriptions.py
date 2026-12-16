"""Scalar integration of optimal binary subscriptions. See subscriptions.md."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from school import save

VALUES=(.05,.10,.15,.2,.25,.3,1/3,.38,.4,.5,.65,.75,1.)


def abc(s,b):
    return (3*s-2)*s,b*(2*s-1),b*b


def edges(b,disclosed=False):
    """Balances leaving Z, entering conjunction, entering X. Use 1 for no switch."""
    assert 0 < b <= 1.
    def h_z(r):
        a,d,c=abc(r,b)
        return a+2*d-2*c
    def x_h(r):
        a,d,c=abc(r,b)
        return 2*a-2*d-c
    def partial(r):
        a,d,c=abc(r,b)
        return 2*a+d-c
    if b<1/3 and not disclosed:
        u=(1+b)/2
        v=brentq(partial,u,2/3)
    else:
        u=v=brentq(h_z,.5,1.)
    w=brentq(x_h,2/3,1.) if x_h(1.)>0 else 1.
    assert .5<=u<=v<=w
    return u,v,w


def protocol(r,b,path):
    """Absolute correlations for the assigned channel on the positive half."""
    u,v,w=path
    if r<=u:
        return 0.,1.
    if r<v:
        a,d,c=abc(r,b)
        h=.5*(np.sqrt(1-4*(d-c)/a)-1)
        assert 0<=h<=1
        return h/np.sqrt(1+2*h),1/np.sqrt(1+2*h)
    if r<=w:
        return 1/np.sqrt(3),1/np.sqrt(3)
    return 1.,0.


def measure(b,path,kind,stop=1.):
    def value(r):
        x,z=protocol(r,b,path)
        d=x*r+z*b
        if kind=="slope":
            return 2*x*d
        if kind=="buy":
            return d*d
        if kind=="pay":
            return d*d-2*(1-r)*x*d
        raise ValueError(kind)
    return quad(value,0,stop,epsabs=1.e-12,epsrel=1.e-12,
                points=[j for j in path if j<stop])[0]


def price(r,b,path):
    x,z=protocol(r,b,path)
    return (r*x+b*z)**2-measure(b,path,"slope",r)


def accounts():
    for b in VALUES:
        path=edges(b)
        public=edges(b,True)
        u,v,w=path
        f=measure(b,path,"pay")
        d=measure(b,public,"pay")
        k=(1+np.sqrt(1+3*b*b))/3
        old=b*b+(1-k)*(k*k-b*b)
        assert f>=d-1.e-11 and d>=old-1.e-11
        assert d>=max(b*b,4/27)-1.e-11
        assert (f>d+1.e-11)==(b<1/3)
        yield dict(b=b,common_share=u,private_random_share=v-u,joint_share=w-v,
                   relative_share=1-w,one_report=max(b*b,4/27),
                   single_welfare=max(b*b,1/3),two_reports=old,
                   disclosed_menu=d,menu=f,private_edge=f-d,benefit=measure(b,path,"buy"),
                   first_fee=b*b,conjunction_fee=price((v+w)/2,b,path),
                   highest_fee=price(1.,b,path))


if __name__=="__main__":
    save(Path(sys.argv[1])/"subscriptions.csv",accounts())
