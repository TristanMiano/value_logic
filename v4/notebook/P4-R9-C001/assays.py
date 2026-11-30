"""What do sparse observations of return or preference change identify?"""
from fractions import Fraction as F
from itertools import product


def boundary_profile(local_odds):
    # r=q/p at each interior level. Increment sizes satisfy d[i+1]=r[i]*d[i].
    gaps=[F(1)]
    for odds in local_odds:
        gaps.append(gaps[-1]*odds)
    scale=sum(gaps)
    h=[F(0)]
    for gap in gaps:
        h.append(h[-1]+gap/scale)
    return h


def inverse(h):
    return [(c-b)/(b-a) for a,b,c in zip(h,h[1:],h[2:])]


def free_choice(accuracy,noise):
    selected=match=F(0)
    for theta,c,t0,t1 in product((0,1),repeat=4):
        p=F(1,2)*(accuracy if c==theta else 1-accuracy)
        p*= (1-noise if t0==theta else noise)*(1-noise if t1==theta else noise)
        if c!=t0:
            selected+=p
            if c==t1:
                match+=p
    return match/selected


def assigned(signed_plus,signed_minus,noise):
    observed=lambda p:noise+(1-2*noise)*p
    apparent=observed(signed_plus)-observed(signed_minus)
    low=max(F(0),signed_plus-signed_minus)
    high=min(signed_plus,1-signed_minus)
    return apparent,low,high


def main():
    n=4
    for odds in ([F(1)]*3,[F(4),F(1,4),F(4)]):
        h=boundary_profile(odds)
        assert inverse(h)==odds and h[2]==F(1,2)
        print("local odds",*[str(x) for x in odds],"boundary profile",*[str(x) for x in h])
    for odds in product((F(1,4),F(2,3),F(1),F(3,2),F(4)),repeat=3):
        h=boundary_profile(odds)
        assert tuple(inverse(h))==odds
        deviation=max(abs(v-F(i,n)) for i,v in enumerate(h))
        if 2*n*deviation<1:
            bound=(1+2*n*deviation)/(1-2*n*deviation)
            assert all(1/bound<=r<=bound for r in odds)
    a,e=F(9,10),F(1,4)
    print("stable end, apparent agreement with choice after opposite baseline",free_choice(a,e))
    assert free_choice(a,e)==e*(1-e)/(a*e+(1-a)*(1-e))==F(5,8)
    obs,low,high=assigned(F(7,10),F(4,10),F(1,10))
    print("assigned +- experiences, observed difference / upward switch bounds",obs,low,high)
    assert (obs,low,high)==(F(6,25),F(3,10),F(3,5))


if __name__=="__main__":
    main()
