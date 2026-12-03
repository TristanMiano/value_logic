"""Global all-belief financing threshold, certified by exact rational interval bounds."""

from collections import Counter
from fractions import Fraction as F
from functools import cache

from funding_certificate import exact_market
from rule_accounts import mirror
from workshop_records import OUTSIDE, files, lamp_counts


@cache
def denominators(n,total,lit,other):
    m=F(99*n+2,25600)
    def chance(k):
        return F(1,100)+F(98,100)*(99*k+2*F(total,256))/(99*n+2)
    a,b=chance(lit),chance(other)
    e,v=(a+b)/2,(a-b)/2
    return (e,v),(1-e,-v),m*v*v


def markets():
    rows=exact_market()
    c=sum(r[2] for r in rows.values())*2/len(rows)
    M=max(r[0] for r in rows.values() if r[2]==0)
    nstar=min((M-r[0])/(c*r[3]/4) for r in rows.values() if r[2])
    roots=files("everyone wins")
    totals=lamp_counts(roots[0].members)
    flip=mirror(9)
    distinct={}
    for h,root in enumerate(roots):
        classes=[(len(rs),lamp_counts(rs).tolist()) for _,rs in root.boards]
        for x in range(len(OUTSIDE)):
            g0,g1,g2,_=rows[h,x]
            if not g2:
                continue
            raw=tuple(sorted((n,counts[x],counts[flip[x]]) for n,counts in classes))
            key=(int(totals[x]),raw)
            if key in distinct:
                continue
            coeff=Counter()
            for n,lit,other in raw:
                if lit!=other:
                    u,v,w=denominators(n,key[0],lit,other)
                    coeff[u]+=w
                    coeff[v]+=w
            distinct[key]=(g0,g1,g2,tuple((a,b,w) for (a,b),w in coeff.items()))
    return M,nstar,c,distinct.values()


def prove():
    M,nstar,c,rows=markets()
    boxes=symmetric=generic=greatest=0
    for g0,g1,g2,terms in rows:
        d={(a,b):w for a,b,w in terms}
        if g1==0 and all(d.get((a,-b),0)==w for a,b,w in terms):
            # Every pair contributes a positive constant times (1-y)^2/(1-a*y)
            # at y=z^2. This lies below its chord, so the endpoint checks suffice.
            assert g0+nstar*c/4*sum(w/a for a,b,w in terms)<=M
            assert g0+g2<M
            symmetric+=1
            continue
        generic+=1
        def G(z):
            return g0+z*g1+z*z*g2
        def bound(lo,hi,depth):
            nonlocal boxes,greatest
            boxes+=1; greatest=max(depth,greatest)
            near=0 if lo<=0<=hi else min(abs(lo),abs(hi))
            ceiling=max(G(lo),G(hi))+nstar*c*(1-near*near)**2/4*sum(
                w/min(a+b*lo,a+b*hi) for a,b,w in terms)
            if ceiling<=M:
                return
            mid=(lo+hi)/2
            actual=G(mid)+nstar*c*(1-mid*mid)**2/4*sum(w/(a+b*mid) for a,b,w in terms)
            assert actual<=M, ("crossing away from zero",float(mid),float(actual-M))
            if depth>=36:
                raise ArithmeticError("Unresolved enclosure")
            bound(lo,mid,depth+1)
            bound(mid,hi,depth+1)
        bound(F(-1),F(1),0)
    print("critical effective clientele",float(nstar),"distinct symmetric/asymmetric descriptions",
          symmetric,generic,"rational intervals, greatest depth",boxes,greatest)


if __name__=="__main__":
    prove()
