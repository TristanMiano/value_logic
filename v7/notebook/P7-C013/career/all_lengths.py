"""Exact arithmetic check for the all-lengths lesson comparison. Codex (GPT-6)."""
from math import comb
from fractions import Fraction as F

def mistake(n,a,b,d):
    # prior equal, a/d and b/d probabilities of yes
    return F(sum(comb(n,k)*min(a**k*(d-a)**(n-k),b**k*(d-b)**(n-k))
                 for k in range(n+1)),2*d**n)

def run():
    A=lambda n:mistake(n,9999,5000,10000)
    B=lambda n:mistake(n,86,14,100)
    # All later m use m or m+1 in the binomial lower bound for B.
    # A coefficient ^4 = .5^3 * (.9999^.25+.1)^4 < .5^3 * 1.1^4.
    assert F(11,10)**4/8<F(655,1000)**4
    assert F(6939,10000)**2<4*F(86,100)*F(14,100)<F(694,1000)**2
    m=84
    a=F(655,1000)
    b=F(6939,10000)
    assert a**m*(m+2)<b**(m+1)
    assert a*(m+3)<b*(m+2)
    where=[i for i in range(1,m) if A(i)>=B(i)]
    assert where==[1,3]
    assert A(1)>B(1) and A(3)>B(3)
    assert A(1)+A(2)>B(1)+B(2)
    gap=sum(A(i)-B(i) for i in range(1,41))
    beta=F(694,1000)
    tail=beta**41/(2*(1-beta))
    assert gap-tail>F(4,100)
    print('B strictly better on the last decision exactly for',where)
    print('Cumulative gap at 40',float(gap),'B tail at most',float(tail))
    # Fraction of total weight on the final action necessary for a 10-lesson
    # mixture of last-only and equal weighting. This is the last-only mixture weight.
    disadvantage=sum(A(i)-B(i) for i in range(1,11))/10
    advantage=B(10)-A(10)
    print('10-lesson assessment mixture threshold',float(disadvantage/(disadvantage+advantage)))

if __name__=='__main__':
    run()
