"""Check the arithmetic, columns and fixed contrasts without importing study code."""
from math import exp, log, sqrt, isclose
from statistics import mean, stdev
from pathlib import Path
import csv
import hashlib
from itertools import product
from scipy.stats import t

data=Path(__file__).with_name("joins.csv")
assert hashlib.sha256(data.read_bytes().replace(b'\r\n',b'\n')).hexdigest()==(
    'edc2fa092732aaad87b338b61aa42c3cf281ccbef8d85f2917eb1a9ff72d0127')
with data.open() as f:
    raw=list(csv.DictReader(f))
assert len(raw)==576
def batch(tag):
    parts=[row for row in raw if row['name']==tag]
    assert [int(r['seed']) for r in parts]==list(range(173301,173365))
    return [{k:float(x) for k,x in row.items() if k!='name' and x} for row in parts]
def interval(diff,comparisons=8):
    m=mean(diff)
    s=stdev(diff)
    if not s:
        print(m,'constant')
        return m,0.
    w=t.isf(.025/comparisons,63)*s/8.
    print(*(round(x,7) for x in (m,s,m-w,m+w)),2*t.cdf(-abs(8*m/s),63)*comparisons)
    return m,w

for n in (1,2):
    for v in product((.09,.18,.84,1.08),repeat=2*n):
        p,q=v[:2]
        if n==2:
            p*=v[2]
            q*=v[3]
        for i,(x,y) in enumerate(((p,q),(q,p))):
            positive=min(v[i::2])>=.84
            total=.9*x+.08*y
            prob=1/(1+total)
            assert positive==(max(prob,1-prob)<.75)==(1/(1+3*total)<.5)
err=log(12)/128
print('exact oracle abs error',1.1664*(exp(err)-1)/.92)
for name,other in (('buy_edge','buy_center'),('direct_center','direct_edge')):
    a=batch(name)
    b=batch(other)
    for r in a+b:
        for k in '123':
            assert isclose(r['bit'+k],.25*r['yes'+k]+.75*r['no'+k],abs_tol=2e-11)
            assert r['strict'+k]<=min(r['input_full'+k],r['out_full'+k])
        assert r['pair2']==r['b_native'] and r['out_full2']==r['b_native_all']
        assert r['input_full2']<=r['b_external']
        assert r['b_both_all']<=r['b_both']
        assert r['w_native']<=r['w_native_miss'] and r['w_both']<=r['w_both_miss']
    print(name)
    for x,y in [('pair2','pair2'),('b_both_all','out_full2'),
                ('w_native','w_both'),('w_coarse','w_right')]:
        z=b if x==y else a
        m,w=interval([r[x]-s[y] for r,s in zip(a,z)])
        assert m>w
    for x,y in [('b_both','b_external'),('w_external','w_both'),
                ('w_native','w_right'),('w_native','w_coarse')]:
        print(x,y)
        interval([r[x]-r[y] for r in a],1)
    print('all correct native / lower bound returned / inputs alone, counts')
    print(sum(round(64*r['strict2']) for r in a),
          sum(max(0,round(64*(r['input_full2']+r['b_both_all']-1))) for r in a),
          sum(round(64*r['input_full2']) for r in a))
    print('runs with any positive input and imperfect full return')
    print([(int(r['seed']),r['input_full2'],r['b_both_all']) for r in a
           if r['input_full2'] and r['input_full2']>r['b_both_all']])
    assert all(r['b_both_all']==0 or r['b_both_all']==r['input_full2'] for r in a)
assert all(r['pair2']==r['strict2']==1 for r in batch('add'))
