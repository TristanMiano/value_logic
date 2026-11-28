"""Which old calculation claims survive replacing a witness search by period data?"""

from dataclasses import dataclass
from math import isqrt
from statistics import median


@dataclass(frozen=True)
class Period:
    quotients: tuple[int, ...]
    x: int
    y: int


def generate(rad):
    root=isqrt(rad)
    if rad<2 or root**2==rad:
        raise ValueError("A positive nonsquare above one is required")
    m,den,a=0,1,root
    p2,p1,q2,q1=0,1,1,0
    terms=[]
    while True:
        p2,p1=p1,a*p1+p2
        q2,q1=q1,a*q1+q2
        m=den*a-m
        den=(rad-m*m)//den
        a=(root+m)//den
        terms.append(a)
        if den==1:
            assert m==root and a==2*root
            return Period(tuple(terms),p1,q1)


def check(rad, certificate):
    """Verify the first return, including integer division and the signed norm."""
    root=isqrt(rad)
    if rad<=1 or root*root==rad or not certificate.quotients:
        return False
    m,d,coefficient=0,1,root
    previous, current=(0,1),(1,0)
    seen=set()
    for index,stated in enumerate(certificate.quotients,1):
        px,py=current
        previous,current=current,(coefficient*px+previous[0],coefficient*py+previous[1])
        m=d*coefficient-m
        new_d,remainder=divmod(rad-m*m,d)
        if remainder or new_d<=0:
            return False
        d=new_d
        coefficient=(root+m)//d
        if coefficient!=stated or (m,d) in seen:
            return False
        seen.add((m,d))
        if (d==1)!=(index==len(certificate.quotients)):
            return False
    x,y=current
    return ((x,y)==(certificate.x,certificate.y) and m==root and d==1
            and x*x-rad*y*y==(-1)**len(certificate.quotients))


def first_witness(rad, deadline):
    for y in range(1,deadline+1):
        square=rad*y*y-1
        x=isqrt(square)
        if x*x==square:
            return x,y
    return None


def modulus_obstruction(rad):
    # 4 or a prime divisor that is 3 mod 4 rules out x^2 = -1 modulo that divisor.
    if rad%4==0:
        return 4
    remainder=rad
    prime=2
    while prime*prime<=remainder:
        if remainder%prime==0:
            if prime%4==3:
                return prime
            while remainder%prime==0:
                remainder//=prime
        prime=3 if prime==2 else prime+2
    return remainder if remainder%4==3 else None


def main():
    records=[]
    for rad in range(2,5001):
        if isqrt(rad)**2==rad:
            continue
        period=generate(rad)
        assert check(rad,period)
        # A verifier that accepted twice an odd minimal period could declare a
        # genuinely solvable instance insoluble. No repeated or truncated proof passes.
        assert not check(rad,Period(period.quotients*2,period.x,period.y))
        assert not check(rad,Period(period.quotients[:-1],period.x,period.y))
        length=len(period.quotients)
        solution=(period.x,period.y) if length%2 else None
        direct=first_witness(rad,1000)
        assert direct==(solution if solution and solution[1]<=1000 else None)
        obstruction=modulus_obstruction(rad)
        if obstruction is not None:
            assert rad%obstruction==0 and solution is None
            assert all((x*x+1)%obstruction for x in range(obstruction))
        records.append((rad,length,solution,obstruction))
    positive=[r for r in records if r[2]]
    modular=[r for r in records if r[3]]
    print("Nonsquare inputs / soluble / insoluble / elementary modular exclusions",
          len(records),len(positive),len(records)-len(positive),len(modular))
    print("Direct-search deadline / witnessed / soluble still open / cases settled including modular checks")
    for deadline in (10,100,1000,10000,10**6,10**12):
        hits=sum(bool(r[2] and r[2][1]<=deadline) for r in records)
        print(deadline,hits,len(positive)-hits,hits+len(modular))
    lens=[r[1] for r in records]
    remaining=[r for r in records if not r[3] and not(r[2] and r[2][1]<=100)]
    print("Period length, median / maximum / total canonical quotient updates",
          median(lens),max(lens),sum(lens))
    print("Remaining after retained y<=100 and modular decisions / positive / quotient updates",
          len(remaining),sum(bool(r[2]) for r in remaining),sum(r[1] for r in remaining))
    print("Budget, verified first returns")
    for budget in (4,8,16,32,64,128):
        print(budget,sum(l<=budget for l in lens))
    biggest=max(positive,key=lambda r:r[2][1])
    print("Greatest first soluble denominator: D, period, decimal digits",biggest[0],biggest[1],
          len(str(biggest[2][1])))
    for r in records:
        if r[0] in (2,13,34,61,661):
            print("D, period, first witness, obstruction",*r)


if __name__=="__main__":
    main()
