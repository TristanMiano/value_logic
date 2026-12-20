"""Check the gain and input compositions using exact rational arithmetic."""
from fractions import Fraction as F


def fixed(zone,x,K,a,t):
    def take(point,where):
        assert where!=0
        return point if where>0 else F(0)
    v = take(x+K*t,x+K*zone)-take(x-K*t,x-K*zone)-K*t
    w = take(t+K*x,zone+K*x)-take(t-K*x,zone-K*x)-K*x
    return a*v+(1-a)*w


def f(x,K,a,t):
    act = lambda v:max(F(0),v)
    p = act(x+K*t)-act(x-K*t)-K*t
    q = act(t+K*x)-act(t-K*x)-K*x
    return a*p+(1-a)*q


def audit():
    n=0
    for x in (-1,1):
        for K in range(2,11):
            for j in range(-8,13):
                a=F(j,4)
                up=fixed(1,x,K,a,0)
                um=fixed(-1,x,K,a,0)
                A=fixed(1,x,K,a,1)
                B=fixed(-1,x,K,a,-1)
                assert f(x,K,a,1)==A==x
                assert f(x,K,a,-1)==B==-x
                assert f(x,K,a,0)==0
                assert (up-um)/2==a*x
                slope=(A-up+um-B)/2
                assert slope==x*(1-a)
                jump=-K*a*x
                for k in range(25):
                    t=F(k,24)
                    d=(f(x,K,a,t)-f(x,K,a,-t))/2
                    assert d-x+(1-t)*slope==jump*max(F(0),F(1,K)-t)
                    n+=1
    assert f(1,5,0,F(1,4))==F(1,4)<F(1,2)<f(1,5,1,F(1,4))==1
    print('exact cue changes',n)


if __name__=='__main__':
    audit()
