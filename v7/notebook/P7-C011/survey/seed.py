"""Exact interval certificate for opposite recoveries, standard library."""
from fractions import Fraction as F
import math


def proof(t,s=F(3,10),u=F(9,100),x=F(1,20),K=F(17),digits=36,days=5000):
    U=4*(1-(1-s*F(38,100))**6)-3*s*s-F(1,20)
    S=U+F(1,20)-5*s*s
    D=U-S
    Q=K+S
    h=S/Q
    assert 0<h<t<S/U and u<t and (1-u)*x<=1-u/t and 0<D
    def step(x,u):
        W=K+(S+D*u)*x
        return Q*(1-u)*x/W,u*(K+t*U*x)/W
    scale=10**digits
    def low(z):
        return F(math.floor(z*scale),scale)
    def high(z):
        return F(math.ceil(z*scale),scale)
    X=x
    V=u
    for i in range(days):
        # x' increasing in x, decreasing in u. u' has opposite signs.
        assert 0<x<=X<=1 and 0<u<=V<=t
        if V<h:
            return 1,i,float(x),float(V)
        if u>h:
            d=(u-h)/2
            # u*g(u) increasing above 0. g(t) positive here.
            C=V*(S+D*V-t*U)/K
            if C*X*K<Q*d*d:
                return 0,i,float(X),float(u)
        a,b=step(x,V)
        c,d=step(X,u)
        x,V=low(a),high(b)
        X,u=high(c),low(d)
    return -1,days,float(x),float(u)


if __name__=='__main__':
    for t in [F(12,100),F(6,10)]:
        ans=proof(t)
        print(t,ans)
        assert ans[0]==int(t<F(1,2))
