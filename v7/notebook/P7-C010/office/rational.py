"""Algebra cross-checks against exact ex ante prices, P7-C010."""
from fractions import Fraction as F
from itertools import product


def realized(v,k,tau,d,a,w,t,L):
    # Sum unconditional probability and payoff on {z, possibly flipped report}.
    # Without message each successor uses zero. Integrate the uniform fee directly.
    def total(disclose):
        s=F(0)
        for z,y in product([-1,1],repeat=2):
            prob=(1+t*z*y)/4
            cut=y*t*w if disclose else F(0)
            s+=prob*((cut+L)*(a*v+k)*z-tau*(cut*cut-L*L)/2)/(2*L)
        return s+d*disclose
    return total(1)-total(0)


def identify(B,L,r,h):
    d=B(1,0)
    bill=(2*d-B(1,h)-B(1,-h))*2*L/(r*h*h)
    v=L*(B(1,h)-B(-1,h))/(r*h)
    k=L*(B(1,h)-B(1,-h))/(r*h)-v
    return v,k,bill,d


def integral(p,m,c):
    # Evaluate the integral of (p*m-x)*3/14*(1+4*x*x) from x=0 to c.
    return F(3,14)*(p*m*(c+4*c**3/3)-c*c/2-c**4)


def run():
    n=0
    for v,k,b,d,t,L in product([F(-3,5),F(3,10),F(0)],[F(-2,7),F(2,5),F(0)],
            [F(0),F(1,3),F(1)],[F(-1,7),F(0)],[F(1),F(3,4)],[F(1),F(8,5)]):
        def B(a,w):
            return realized(v,k,b,d,a,w,t,L)
        h=F(1,4)
        assert (v,k,b,d)==identify(B,L,t*t,h)
        for a,w in product([F(1),F(-3,5),F(0)],[F(-1),F(1,8),F(0),F(9,10)]):
            assert B(a,w)==d+t*t*(2*(a*v+k)*w-b*w*w)/(4*L)
            n+=1
    print('uniform prices checked',n)
    v=F(3,5)
    partial=integral(v,F(1,2),F(1,2))
    full=integral(v,F(1),F(1))
    tailored=integral(v,F(1),v)
    assert (partial,full)==(F(3,1120),F(-3,140))
    assert tailored==F(3,14)*(v*v/2+v**4/3)
    for i in range(-128,129):
        m=F(i,128)
        assert partial-integral(v,m,m)==F(3,70)*(m*m-F(1,4))**2
    print('partial, full, tailored', partial,full,tailored,float(tailored))


if __name__=='__main__':
    run()
