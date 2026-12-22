"""Exact lower envelope for personally authorized bundles of changes."""
from fees import T, DEN, days
from verify import F, require, one, row, cost
from itertools import product

W=267525
E=557195
OPT=248589


def frontier(start):
    # Minimize local cost separately at fixed decoder, transition
    # probability and Hamming distance. Holding the transition fixed
    # ensures the other seat's expected occupancy does not change.
    first,limit,known,short=([F(10)]*11 for _ in range(4))
    for low,high in product(range(4),repeat=2):
        dec=low+(high<<10)
        tabs=[]
        for e in range(2):
            tab={}
            for i in range(256):
                g=dec+(i<<(10*e+2))
                a,p=one(g,e)
                k=(((g^start)>>(10*e))&1023).bit_count()
                tab[k,p]=min(a,tab.get((k,p),99))
            tabs.append(tab)
        for (j,p),a in tabs[0].items():
            for (i,q),d in tabs[1].items():
                k=j+i
                if k>10:
                    continue
                fresh=F(a+d,48)
                lim=F(q*a+p*d,24*(p+q)) if p+q else fresh
                x=days(p,q,0)
                know=F(x*a+(T*DEN-x)*d,24*T*DEN)
                first[k]=min(first[k],fresh)
                limit[k]=min(limit[k],lim)
                known[k]=min(known[k],know)
                short[k]=min(short[k],F(a,24))
    return first,limit,known,short


def check(start):
    first,limit,known,short=frontier(start)
    print("start",start)
    print("day 1",*[str(u) for u in first])
    print("long run",*[str(u) for u in limit])
    print("known office 64 days",*[round(float(u),8) for u in known])
    require(all(x>F(1,4) for x in first[1:6]))
    require(first[6:]==[F(1,4),F(11,48),F(5,24),F(3,16),F(1,6)])
    require(limit[6:]==[F(1,4),F(13,60),F(7,36),F(11,60),F(1,6)])
    for v in (first,limit,known):
        require(v[0]==F(1,4) and v[10]==F(1,6))
        require(all(y>=F(1,4) for y in v[:7]))
        require(all(v[k]>F(1,4)-F(k,120) for k in range(1,10)))
    require(next(i for i,y in enumerate(short) if y<F(1,4))==(2 if start==W else 4))
    step=84229 if start==W else 100617
    require((start^step).bit_count()==6 and (step^OPT).bit_count()==4)
    require(cost(step,1)==cost(step,0)==F(1,4))
    for k,g in enumerate((166157,166669,183053,OPT),7):
        require((start^g).bit_count()==k and (g^OPT).bit_count()==10-k)
        require(cost(g,1)==first[k] and cost(g,0)==limit[k])
        a,d,p,q=row(g)
        require(a<=6 and d<=6 and min(a,d)<6)
    print("capacity and price bounds OK")


if __name__=="__main__":
    check(W)
    check(E)
