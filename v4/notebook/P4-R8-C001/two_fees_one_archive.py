"""A two-price identification check with unknown and case-dependent training access."""
from fractions import Fraction as F
import numpy as np
from scipy.stats import binom
from routing_from_reservations import ring_panel


def main():
    _,v,A,_,_=ring_panel()
    n=1024
    counts=[4381,3595,3202,3102,2757,3215,2645]
    p=np.array(counts)/32256
    mass=np.bincount(A[0])
    # The common factors in the binomial likelihood are positive; compare exact numerators.
    def buys(k,fee):
        return sum(F(int(w),35)*(val-fee)*cnt**k*(32256-cnt)**(n-k)
                   for w,val,cnt in zip(mass,v,counts))>0
    for k,fee in [(81,F(473,6300)),(88,F(72,1000))]:
        assert buys(k,fee) and not buys(k+1,fee)
    high,low=binom.cdf(81,n,p),binom.cdf(88,n,p)
    eligible=np.flatnonzero(np.all((A==6)==(A[0]==6),axis=1))
    left,right = high[A[eligible[0]]],high[A[eligible[1]]]
    shared=np.minimum(left,right)
    print("two observationally equal high-fee populations, mean training access",
          (shared/left).mean(),(shared/right).mean())
    ratio=high/low
    distances=np.max(np.abs(np.log(ratio[A]/ratio[A[0]])),axis=1)
    assert (distances==0).sum()==1
    for ids in (np.arange(len(A)),eligible):
        rest=ids[distances[ids]>0]
        print("possible setups, robust multiplicative exposure factor",len(ids),
              np.exp(distances[rest].min()/2))
    print("seven high-to-low bid ratios",np.round(ratio,6).tolist())
    order=np.sort(ratio)
    print("factor preserving every individual pair of ranks",np.sqrt(order[1:]/order[:-1]).min())


if __name__=="__main__":
    main()
