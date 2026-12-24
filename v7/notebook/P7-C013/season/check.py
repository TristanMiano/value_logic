"""P7-C013. Finite verification of every competing schedule by counting
root masks in the polynomial example. Run python check.py DEST.
"""
import csv
import sys
from collections import Counter
from decimal import Decimal as D, getcontext
from itertools import product, combinations
from pathlib import Path
from math import comb

getcontext().prec = 68
m = D(31) / 128
ln2 = D(2).ln()


def mul(x,y):
    answer = 0
    for i in range(4):
        if y & (1<<i):
            answer ^= x
        x *= 2
        if x & 16:
            x ^= 19   # x^4+x+1
    return answer


def law(d,r):
    counts = Counter()
    for coeff in product(range(16),repeat=d):
        mask = 0
        for i in range(r):
            y = 0
            for u in coeff:
                y = mul(y,i)^u
            if y == 0:
                mask |= 1<<i
        counts[mask] += 1
    groups = Counter()
    for mask,n in counts.items():
        groups[mask.bit_count()] += n
    assert groups[r] == 1 and sum(groups.values())==16**d
    # Verify symmetry over masks, not just the counts by size.
    for hits,n in groups.items():
        for positions in combinations(range(r),hits):
            assert counts[sum(1<<i for i in positions)]*comb(r,hits)==n
    return {k:D(v)/16**d for k,v in groups.items()}


def factor(s,h):
    return D(2)**(4*h-3*s)


def mean_factor(r,s,h):
    # Conditional on h empty dates, a fixed set of s skips includes
    # j empty dates with hypergeometric probability.
    return sum(factor(s,j)*comb(h,j)*comb(r-h,s-j)
               for j in range(s+1))/comb(r,s)


def check(d,r):
    w = law(d,r)
    p = w[r]
    z = {h:factor(r,h) for h in w}
    def deriv(a):
        return sum(w[h]*(v-1)/(1+a*(v-1)) for h,v in z.items())
    initial = deriv(0)
    if initial <= 0:
        share = D(0)
    else:
        lo,hi = D(0),D(1)
        for _ in range(200):
            mid = (lo+hi)/2
            if deriv(mid) > 0:
                lo = mid
            else:
                hi = mid
        share = (lo+hi)/2
    den = {h:1+share*(v-1) for h,v in z.items()}
    slopes = [sum(w[h]*mean_factor(r,s,h)/den[h] for h in w)
              for s in range(r+1)]
    assert abs(slopes[0]-1)<D('1e-48')
    assert max(slopes[1:-1])<1
    if share:
        assert abs(slopes[-1]-1)<D('1e-48')
    else:
        assert slopes[-1]<1
    skip = share*z[r]/den[r]
    assert (share>0)==(r>=4*d)
    if share:
        assert 0<skip-1+1/(p*2**r)<1/D(2)**r
    surplus = sum(w[h]*den[h].ln()/ln2 for h in w)/5
    entropy = -(p*p.ln()+(1-p)*(1-p).ln())/ln2
    plain = max(0,(r*p-entropy)/5)
    assert (plain>0)==(r>=4*d+2)
    epsilon = max(0,initial/(1+initial-m**r))
    return [d,r,p,share,skip,max(slopes[1:-1]),surplus,plain,epsilon]


if __name__ == '__main__':
    dest = Path(sys.argv[1])
    dest.mkdir(exist_ok=True,parents=True)
    with (dest/'calendar.csv').open('w',newline='',encoding='utf8') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow('order dates empty cancel given_empty max_partial net deterministic max_contamination'.split())
        for d in (1,2,3):
            for r in range(4*d-1,17):
                row = check(d,r)
                out.writerow([format(x,'.10g') if isinstance(x,D) else x for x in row])
