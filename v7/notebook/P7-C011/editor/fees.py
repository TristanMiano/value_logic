"""All-price certificate for the temporary menu. Standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from verify import one, require

T=64
DEN=8**(T-1)
S=4*24*T*DEN
OFF=sum(1<<(3+10*e+2*j) for e in range(2) for j in range(4))
E=557195
OPT=248589


@lru_cache(None)
def days(p,q,e):
    """Days spent under editor 0 times DEN, for a fixed opening e."""
    a=1-e
    h=a
    scale=1
    for _ in range(T-1):
        a=(8-p-q)*a+q*scale
        h=8*h+a
        scale*=8
    return h


def lines(r,s):
    """Three price lines C[i]+i*z with z = fee*S/2."""
    a,p,f=r
    d,q,h=s
    denied0=f*2*T*DEN
    denied1=h*2*T*DEN
    opened0=2*((a-d)*days(p,q,0)+d*T*DEN)
    opened1=2*((a-d)*days(p,q,1)+d*T*DEN)
    return (denied0+denied1,min(denied0+opened1,denied1+opened0),opened0+opened1)


def local(g,e):
    return one(g,e)+(one(g&~OFF,e)[0],)


def bill(g):
    return lines(local(g,0),local(g,1))


A=bill(639115)[2]
B=bill(32909)[1]
C=bill(32911)[2]
D=bill(557197)[0]
H=bill(557199)[2]
J=bill(557193)[0]
edges=[0,B-A,B-C,(D-C)//2,(D-H)//2,(J-H)//2,S//8]
laws=[(A,2),(B,1),(C,2),(D,0),(H,2),(J,0)]
paths=[
  [E,573579,639115,641163,641167,641165,641037,641293,641805,772877,OPT],
  [E,557199,32911,32909,32781,33037,33549,35597,51981,117517,OPT],
  [E,557199,557197,557069,557325,557837,559885,576269,641805,772877,OPT],
  [E,557193,557197,557069,557325,557837,559885,576269,641805,772877,OPT],
]


def check_upper():
    require(all(a<b for a,b in zip(edges,edges[1:])))
    for j,(c,k) in enumerate(laws):
        a,b=edges[j:j+2]
        if j>0:
            u,v=laws[j-1]
            require(c+k*a==u+v*a)
        print(float(F(a*2,S)),float(F(b*2,S)),float(F(c,S)),k/2)
        path=paths[[0,1,1,2,2,3][j]]
        require(all((x^y).bit_count()==1 for x,y in zip(path,path[1:])))
        for g in path:
            require(any(h+i*a<=c+k*a and h+i*b<=c+k*b for i,h in enumerate(bill(g))))
    print("upper paths OK")


def cross(x,y):
    # The two scores are nondecreasing with slope at most two.
    # Slopes 0 and 2 of target need a single endpoint test each.
    def peak(z):
        return max(min(a,b+z,c+2*z) for a,b,c in (x,y))
    require(peak(edges[1])>=A+2*edges[1])
    require(peak(edges[3])>=D)
    require(peak(edges[5])>=J)
    # For the intermediate slope, find exactly where a mode falls
    # below B+z. The union of these open intervals must be disjoint
    # between the two successive genotypes on the segment.
    lo,hi=edges[1:3]
    def intervals(r):
        a,b,c=r
        if b<B:
            return [(lo,hi)]
        return [(max(lo,a-B),hi),(lo,min(hi,B-c))]
    for a,b in intervals(x):
        for c,d in intervals(y):
            require(max(a,c)>=min(b,d))


def check_lower():
    def possibilities(e):
        return set(tuple(local(k+(m<<(2+10*e)),e) for k in [3,2]) for m in range(256))
    first,second=possibilities(0),possibilities(1)
    for r,t in first:
        for s,u in second:
            cross(lines(r,s),lines(t,u))
    print("all first changes to decoder OK")


def check_contrasts():
    z=F(S*9,80)
    require(80*z==S*9)
    # Every row at office 0 and, by swapping labels, at office 1.
    # The Cartesian product includes incompatible pairs and so gives
    # a conservative superset of all possible differences.
    rows=set(local(j,0) for j in range(4096))
    gaps=set((f-d)*T*DEN-(a-d)*days(p,q,0) for a,p,f in rows for d,q,h in rows)
    for price in (0,45,35,12,20):
        unit=200*24*T*DEN
        least=min(abs(200*i-price*24*T*DEN) for i in gaps if 200*i!=price*24*T*DEN)
        require(100000*least>unit)
    affordable=[]
    for i in range(20):
        a,b,c=bill(E^(1<<i))
        require(min(b+z,c+2*z)>S//2)
        if a<=S//2:
            affordable.append(i)
    require(affordable==[0,1,3,5,7,9,10,11,13,15,17,19])
    require(all(bill(g)[0]<=S//2 for g in paths[3]))

    def relieved(g):
        line=bill(g)
        i=min(range(3),key=lambda j:line[j]+z*j)
        return line[i]
    path=[E,557199,819343,819599,819597,819469,819981,822029,838413,903949,1035021,772877,OPT]
    require(all((x^y).bit_count()==1 for x,y in zip(path,path[1:])))
    require(relieved(E)==S//4)
    peak=min(relieved(E^(1<<i)) for i in range(20))
    require(peak==max(map(relieved,path)))
    print("first mutants, heritable choices and waived fee OK",float(F(peak,S)))


if __name__=="__main__":
    check_upper()
    check_lower()
    check_contrasts()
