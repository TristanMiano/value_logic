"""Deterministic checks and single-exam inference from observed services."""
from fractions import Fraction
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.stats import binom
from review import table


def paid(n,h,l,price):
    # Current service averages .75. On failure the customer hires the
    # independent other candidate. No observation of the rejected answer.
    p = .5+.2*h+.1*l
    hit = .75+(.04*h-.02*l)/p
    a,b = price.numerator,price.denominator
    ans = 0.
    for k in range(1,n):
        # k successful demonstrations, j current successes after failures
        j = np.arange(n-k+1,dtype=np.int64)
        needed = (a*n*(n-k)+b*k*j)//(b*(n-k))
        tail = binom.sf(needed,k,hit)
        ans += binom.pmf(k,n,p)*(binom.pmf(j,n-k,.75) @ tail)
    return ans


def audit(root):
    seeds = [int(np.random.SeedSequence([base,k,p]).generate_state(1)[0])
             for base,low,paths in [(271861,1000,(1,*range(10,18),30,40,41)),
                                     (598827,2000,(1,2,3))]
             for k in range(low,low+128) for p in paths]
    assert len(seeds)==len(set(seeds))==1920
    with (root/'tables/worlds.csv').open() as f:
        schools = list(csv.DictReader(f))
    observations = []
    for key in range(1000,1128):
        rows = {r['name']:r for r in schools if int(r['index'])==key}
        assert len(rows)==25
        high = {'index':key}
        for label,r in rows.items():
            if label=='old' or label.endswith('_grant'):
                continue
            h,l = float(r['keepH']),float(r['keepL'])
            mode = 0 if label=='gap' else (-1 if label in ('opposed','required') else 1)
            assert abs(float(r['advantage'])-mode*(.04*h-.02*l))<1.e-9
            if label!='alternative':
                assert float(r['joint'])<=-.02*(h+l)-float(r['bill'])+1.e-9
            high[label] = int(float(r['audits'])>.5)
        observations.append(high)
    table(root,'majority',observations)
    print('Majority test uptake',[(k,sum(r[k] for r in observations)) for k in high if k!='index'])
    output = []
    for h,l in ((1,0),(1,1),(0,0)):
        for price in (Fraction(27,1000),Fraction(27,2000)):
            for n in (64,256,1024):
                prob = paid(n,h,l,price)
                output.append(dict(h=h,l=l,n=n,price=float(price),gain=.04*h-.02*l,
                                   purchase=prob))
    table(root,'evidence',output)


if __name__=='__main__':
    audit(Path(sys.argv[1]))
