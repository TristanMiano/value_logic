"""Deeper literal replay, price polytope and saved-study consistency checks."""
from pathlib import Path
from itertools import combinations
import argparse
import csv
import numpy as np
from scipy.optimize import linprog,OptimizeWarning
import warnings
from scipy.stats import binomtest,t
import league as L
from literal import play,exact
import archive as A
import choice as C
import pressure as P


def deep():
    """Numerical scalar minimax independently of all set operations."""
    checked=0
    for n in [8,26]:
        for m in [9,10]:
            b,loc,word,x,tree=L.generate(n,4,m,40077+n+m,0)
            # Control the cost of a Python replay by choosing the smallest tree.
            i,j=np.unravel_index(np.where(loc<0,1e10,tree[:,:,0]).argmin(),loc.shape)
            before=b[i]
            after=dict(play(before,1))[divmod(int(loc[i,j]),n)]
            strict=[A.reward(z) for z in A.ORDERS]
            jobs=np.array(strict+P.PAY.tolist())
            truth,leaves=exact(after,-1,jobs)
            assert leaves==tree[i,j,1]
            assert np.allclose(truth,A.scores(word[i,j],jobs))
            checked+=leaves
    print('Literal nine and ten vacancies, four openings, leaves',checked)


def corners():
    # Work in sixths. Every candidate is determined by four binding
    # inequalities and the equality that sums all five coordinates to zero.
    answers=set()
    for rows in combinations(P.DESIGN,4):
        m=np.stack([[1]*5,*rows])
        if round(np.linalg.det(m))==0:
            continue
        rhs=np.array([0,-6,-6,-6,-6])
        x=np.rint(np.linalg.solve(m,rhs)).astype(int)
        if np.all(P.DESIGN@x>=-6):
            assert np.array_equal(m@x,rhs)
            answers.add(tuple(x))
        else:
            assert (P.DESIGN@np.linalg.solve(m,rhs)).min()<-6-1e-8
    assert answers==set(map(tuple,P.CORNERS))
    assert np.isclose(np.abs(P.VERTICES-1/15).sum(0).max()/2,16/45)
    x=P.PAY[:15]
    signs=np.array([a!=b for a,b in combinations(x.T,2)]).astype(float)
    eq=np.vstack([np.ones(15),signs])
    assert np.linalg.matrix_rank(eq)==11
    assert np.allclose(eq@P.VERTICES,eq.mean(1,keepdims=True))
    # Independent LP over the original 15 probabilities for test objectives.
    for d in np.random.default_rng(317).normal(size=(20,15)):
        with warnings.catch_warnings():
            # Forward the one-thread cap directly to HiGHS.
            warnings.filterwarnings('ignore',category=OptimizeWarning,
                                    message='Unrecognized options detected.*threads.*')
            price=linprog(d,A_eq=eq,b_eq=eq.mean(1),method='highs-ds',options={'threads':1})
        assert price.success and abs(price.fun-(d@P.VERTICES).min())<1e-9
    # Direct movement computation on a separate game sample.
    for n in (8,26):
        v=L.generate(n,1024,6,65443+n,0)[2]
        c=C.profile_sample(v)[0]
        c=(c[:,:15]+c[:,::-1][:,:15])/2
        d=c-c[C.AIM]-P.PRICE
        d[C.AIM]=1.
        radius,relative,cens=P.motion(d)
        if not cens and radius>0:
            for r in (radius,relative):
                assert 0<r<1.
            base=d.mean(1)
            edge=base-radius*np.ptp(d,axis=1)
            assert np.isclose(edge.min(),0.)
            k=np.argmin(edge)
            p=np.ones(15)/15
            p[d[k].argmax()]-=radius
            p[d[k].argmin()]+=radius
            assert p.min()>=0 and np.isclose(d[k]@p,0.)
            extreme=d.argsort(axis=1)
            weights=np.r_[[1+relative]*7,1,[1-relative]*7]/15
            assert np.isclose((np.take_along_axis(d,extreme,1)@weights).min(),0.)
    print('All 45 vertices, direct LP comparison, purpose distances OK')


def intervals(base):
    rows=list(csv.DictReader((base/'pressure_checks.csv').open()))
    panels=list(csv.DictReader((base/'purpose_blocks.csv').open()))
    assert len(rows)==42 and len(panels)==384
    for r in rows:
        if int(r['binary']):
            x=binomtest(round(float(r['mean'])*64),64).proportion_ci(1-.05/42)
            assert np.allclose(x,[float(r['lo']),float(r['hi'])],rtol=0,atol=1e-10)
        assert int(r['clears'])==int(float(r['lo'])>float(r['target']))
    for study in ('neural','pool'):
        rows=list(csv.DictReader((base/(study+'_checks.csv')).open()))
        panels=list(csv.DictReader((base/(study+'_blocks.csv')).open()))
        for r in rows:
            col=r.get('effect',r.get('name'))
            vals=[float(z[col]) for z in panels if z['n']==r['n']]
            assert len(vals)==64
            lo,hi=t.interval(1-.05/len(rows),63,loc=np.mean(vals),
                              scale=np.std(vals,ddof=1)/8)
            assert np.allclose([lo,hi],[float(r['low']),float(r['high'])],rtol=0,atol=1e-9)
    print('Deeper binary intervals and main neural contrasts reconstructed from blocks')


def issues(sources):
    counts=[]
    names=[]
    for directory in sources:
        paths=list(Path(directory).glob('*.bin'))
        assert len(paths)==128,(directory,len(paths))
        names.extend(paths)
        counts.append(sum(p.stat().st_size//16 for p in paths))
    assert sorted(counts)==sorted([393216,1311744,983040,4427776,307200]),counts
    hashes=np.concatenate([np.fromfile(k,dtype='V16') for k in names])
    hashes.sort()
    print('Across all studies repeated canonical digests',int((hashes[1:]==hashes[:-1]).sum()),
          'of',len(hashes))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--tables',type=Path,default=Path(__file__).parent/'tables')
    p.add_argument('--scratch',type=Path,nargs=5)
    args=p.parse_args()
    deep()
    corners()
    intervals(args.tables)
    if args.scratch:
        issues(args.scratch)
