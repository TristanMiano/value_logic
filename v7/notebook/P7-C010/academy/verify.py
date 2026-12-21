"""Two buyers, one collateral question. Python 3.10+, standard library only."""
import csv
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import sys


def bracket(p):
    # The smaller root is simple and is the unique root between 0 and 1.
    def f(u):
        return (1-3*p+(2*p-4)*u+12*p*u**2+(12-14*p)*u**3-(1+p)*u**4)
    a,b=F(0),F(1)
    assert f(a)<0<f(b) and f(F(1,2))==(7-13*p)/16
    for _ in range(90):
        x=(a+b)/2
        if f(x)<=0:
            a=x
        else:
            b=x
    assert b-a<=F(1,2**90)
    return sqrt(float(a)),sqrt(float(b))


def bidder(t,s,p):
    # Project in the original weights. The two feature vectors are (1,0)
    # and (s/sqrt(2),1/sqrt(2)).
    r=1/sqrt(2)
    h,k=1+s*t*r,t*r
    dv=-.4/(h*h+k*k)
    x=.90+dv*h
    y=dv*(s*r*h+r*k)
    assert abs(x+t*y-.50)<1.e-12
    assert max(abs(x),abs(y))<=1.
    return x,y,((1-p)*(x-.5)**2+p*y*y)/4


def result(p):
    lo,hi=bracket(p)
    m,n=bidder(lo,-1,float(p)),bidder(lo,1,float(p))
    assert max(abs(x-y) for s in (-1,1)
               for x,y in zip(bidder(hi,s,float(p)),bidder(lo,s,float(p))))<1.e-11
    skip=.04*(1-float(p))
    both=m[-1]+n[-1]+.0008
    one=skip+.0004
    if p==F(7,10):
        assert both<one and all(b[-1]+.0004<skip for b in [m,n])
        assert all(b[1]<-.01 for b in [m,n])
    if p==F(4,5):
        assert one<both and n[-1]>skip
    for s in [-1,1]:
        assert bidder(-s/sqrt(2),s,float(p))[-1]<1.e-20
        x,y,l=bidder(1,s,float(p))
        assert max(abs(x-.7),abs(y+.2),abs(l-.01))<1.e-12
    return [float(p),lo,*m,*n,skip,both,one]


if __name__=='__main__':
    folder=Path(sys.argv[1])/'tables'
    folder.mkdir(parents=True,exist_ok=True)
    with (folder/'common.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('p t mx my mloss px py ploss skip both_paid one_paid'.split())
        for q in (F(1,2),F(7,13),F(7,10),F(4,5)):
            v=result(q)
            w.writerow(['%.10g'%(x if abs(x)>1.e-14 else 0.) for x in v])
