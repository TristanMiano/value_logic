"""What survives when every predecessor and ruler is eventually replaced."""
from fractions import Fraction as F
from itertools import permutations,product
from math import comb,ceil,log

from scipy.stats import binom


def compose(g,h):
    return tuple(g[x] for x in h)


def inverse(g):
    return tuple(g.index(i) for i in range(len(g)))


def move(g,mask):
    return sum(1<<g[i] for i in range(len(g)) if mask>>i&1)


def semantic():
    eye=(0,1,2,3)
    swap=(1,0,2,3)
    next_code=(1,2,3,0)
    products={eye}
    nominal=eye
    constraints=[]
    keep=0b0011
    for i in range(4):
        constraints.append(compose(inverse(nominal),compose(swap,nominal)))
        products={compose(next_code,compose(k,p)) for k,p in product((eye,swap),products)}
        nominal=compose(next_code,nominal)
        actual=[a for a in range(16) if len({move(g,a) for g in products})==1]
        predicted=[a for a in range(16) if all(move(k,a)==a for k in constraints)]
        assert actual==predicted
        print("new ruler",i+1,"allowed dictionaries",len(products),
              "ancestral Boolean fragment",len(actual),"need witness on this link for {0,1}:",
              move(constraints[-1],keep)!=keep)
    # Random choices of intervening nominal permutations check the conjugation.
    gens=list(permutations(range(3)))
    eye=(0,1,2)
    sub=(eye,(1,0,2))
    for path in product(gens,repeat=3):
        ref=eye
        words={eye}
        ks=[]
        for g in path:
            ks.append(compose(inverse(ref),compose(sub[1],ref)))
            words={compose(g,compose(k,p)) for p,k in product(words,sub)}
            ref=compose(g,ref)
        for a in range(8):
            assert (len({move(w,a) for w in words})==1)==all(move(k,a)==a for k in ks)
    print("conjugation and material fragments checked on 216 noncommuting paths")


def financing():
    r=F(3,5)
    cost,beta=F(1,100),F(99,100)
    # An equally likely old polarity gives a future uniform-price job chance
    # .2 or .8. Knowing the correct one earns extra variance/2 = .045.
    value=F(45,1000)
    expected=(r*value-cost)/(1-(1-r)*beta)
    print("engaged business value",expected,float(expected),"workpieces per handover",1/r)
    for t in (10,100,1000,10000):
        h=ceil(log(1-.95**(1/t))/log(1-float(r)))
        attained=(1-(1-float(r))**h)**t
        n=1
        while True:
            err=binom.cdf(n//2,n,.8)
            advantage=(1-2*err)**t
            if (1+advantage)/2>=.95:
                break
            n+=2
        capped=(1-(1-float(r))**h)/float(r)
        print("handovers",t,"erasure cap for 95% all certified",h,"attained",round(attained,6),
              "scheduled / stop-at-first expected attempts per link",h,round(capped,5),
              "fixed noisy reads/link for 95% terminal accuracy",n)
    for n in range(1,14,2):
        k=(n-1)//2
        rho=F(4,5)
        err=lambda m:sum(F(comb(m,j))*rho**j*(1-rho)**(m-j) for j in range(m//2+1))
        assert err(n)-err(n+2)==comb(2*k+1,k)*rho**(k+1)*(1-rho)**(k+1)*(2*rho-1)


if __name__=="__main__":
    semantic()
    financing()
