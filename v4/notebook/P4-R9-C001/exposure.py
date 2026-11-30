"""How much can a bounded, publicly assigned copying weight favor a private taste?"""
from fractions import Fraction as F
from itertools import product
from math import comb


def tv(p, q):
    assert min(p+q) >= 0 and sum(p)==sum(q)==1 and len(p)==len(q)
    return sum(abs(a-b) for a,b in zip(p,q))/2


def dot(p, weight):
    return sum(x*y for x,y in zip(p,weight))


def strongest(p, q, high):
    # Vertices suffice: the ratio on any line segment is constant or monotone.
    # This enumeration independently checks the likelihood threshold calculation.
    rows = []
    for weight in product((F(1), high), repeat=len(p)):
        a,b = dot(p,weight), dot(q,weight)
        rows.append((a/b, a-b, weight))
    ratio,_,ratio_weights = max(rows)
    _,gap,gap_weights = max(rows,key=lambda r:r[1])
    threshold = [high if a>ratio*b else F(1) for a,b in zip(p,q)]
    assert dot(p,threshold) == ratio*dot(q,threshold)
    assert gap == (high-1)*tv(p,q)
    assert ratio <= 1+(high-1)*tv(p,q)
    return ratio,ratio_weights,gap,gap_weights


def binomial(horizon, prob):
    return [comb(horizon,k)*prob**k*(1-prob)**(horizon-k) for k in range(horizon+1)]


def main():
    # Ordinary receipt, rare distinctive mark and common favorable mark.
    p=[F(1,10),F(6,10),F(3,10)]
    q=[F(0),F(55,100),F(45,100)]
    ratio,r_weights,gap,g_weights=strongest(p,q,F(4))
    print("public distance, max weight gap, optimal high-weight sets",
          tv(p,q),gap,[i for i,w in enumerate(g_weights) if w==4],
          [i for i,w in enumerate(r_weights) if w==4])
    print("lineage ratio and new share from half",ratio,ratio/(1+ratio))
    # The two pure signs choose different private displays but pay the same charge.
    for fee in (F(0),F(1,10),F(3,10),F(1)):
        for b in (F(1,5),F(3,5)):
            records=[(fee if fee<b else 0, sign if fee<b else "plain") for sign in ("red","blue")]
            assert records[0][0]==records[1][0]
            if 0 < fee < b:
                assert records[0][1] != records[1][1]
    # At fee .3 only high-intensity holders buy. Copying weight is 1 if buying and 2 otherwise.
    for high_given_red,high_given_blue in ((F(1,2),F(1,2)),(F(9,10),F(1,10))):
        a,b=2-high_given_red,2-high_given_blue
        print("high-intensity shares",high_given_red,high_given_blue,"next red share from half",a/(a+b))
    # Rare perfectly distinctive marks versus common diffuse ones, same one-step distance.
    for t in (1,2,5,10,25,50,100):
        exact_mark=1-F(9,10)**t
        weak_hint=tv(binomial(t,F(55,100)), binomial(t,F(45,100)))
        print("horizon",t,"public distance: rare mark / repeated weak hint",
              round(float(exact_mark),6),round(float(weak_hint),6))
        assert weak_hint <= exact_mark
    # Identical single-time marginals and disjoint two-time supports: same vs opposite mark.
    assert tv([F(1,2),F(1,2)],[F(1,2),F(1,2)])==0
    assert tv([F(1,2),0,0,F(1,2)],[0,F(1,2),F(1,2),0])==1


if __name__ == "__main__":
    main()
