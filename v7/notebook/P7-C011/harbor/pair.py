"""What can two installed judges reveal without a record of their predecessor?

Usage and regimes in pair.md. Reuse the original profile learners. New calibration
uses fresh assays only after installation. Cases arrive regardless of either bid.
"""
from fractions import Fraction
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from lessons import benchmarks
from decode import F, val, referendum
from robust import fit_panel
from scipy.optimize import linprog
from scipy.stats import t as student

CASES = {
    "long": {},
    "one": {"stages": 1},
    "short": {"stages": 2},
    "ledger": {"N": 128},
    "split": {"N": 128, "fresh": True},
    "capacity": {"design": "capacity"},
    "blur": {"design": "blur"},
}
OLD = np.arange(11001, 11513)
COUNTS = (64, 256, 1024)


def row(v):
    return v.sum(axis=-1)


def ratio(a, b):
    return np.divide(a, b, out=np.zeros_like(a), where=b > 1e-14)


def project(d, A, B, C):
    """One client, one private case. Flat fallback at nonpositive spread."""
    slope = ratio(A - .5 * B, C - .5 * B**2)
    return .5 + slope[:, None] * (d - .5 * B[:, None])


def error(y, P, Q):
    return row(.5 * (P + Q) * (np.clip(y, 0., 1.) - P / (P + Q))**2)


def second(d, pos, neg):
    # pos and neg are total positive and negative transition frequencies
    # summed across the two populations. Each quantity is nonnegative.
    upper = np.zeros(len(d))
    plug = np.zeros(len(d))
    for q, h in [(d, pos), (-d, neg)]:
        v = q.clip(min=0.)
        upper += h * v.max(axis=1)
        # Cheap rival: estimate the size conditional on the sign and on
        # observing a disagreement, pretending classes were equally frequent.
        plug += h * ratio(row(v*v), row(v))
    return upper, plug


def archive(P, Q, rho, a, learned, optimal):
    """Check moment and regret identities against the deployment distribution."""
    money = []
    for n in (0, 1):
        q, ideal = learned[:, n], optimal[:, n]
        w = P + n * Q
        z = P / w
        b = q - a
        old, new, M, inc = referendum(P, Q, rho, a, n, q)
        assert inc.min() > 1e-8
        kappa = 1. + rho * (1. - q - a)
        assert np.allclose(row(w*kappa*b*(b/M[:, None]-z)), 0., atol=1e-11)
        assert np.allclose(old+new, row(w*kappa*b*b), rtol=1e-10, atol=1e-13)
        # At least one ideal class remains uncapped.
        assert (ideal.min(axis=1) < 1.).all()
        mu = ((ideal-a)/z).max(axis=1)
        cap = np.maximum(mu[:, None]*z - (ideal-a), 0.)
        err = q - ideal
        D = row(w*(val(q,a,rho)-val(ideal,a,rho))) - mu*row(P*(F(q,rho)-F(ideal,rho)))
        assert np.all(D + 1e-12 >= .15*row(w*err**2))
        assert np.allclose((M-mu)*inc, row(w*(err-cap)*(F(q,rho)-F(a,rho))),
                           rtol=1e-9, atol=1e-11)
        money.append(M)
    return money


def exact(P, Q, rho, a, x, opt):
    M0, M1 = archive(P, Q, rho, a, x, opt)
    d = x[:, 1] - x[:, 0]
    w = P + Q
    z = P / w
    A, B, C = row(P*d), row(w*d), row(w*d*d)
    h, g = second(d, row(w*d.clip(min=0.)), row(w*(-d).clip(min=0.)))
    assert (C <= h+1e-12).all()
    base = (d+M0[:, None])/M1[:, None]
    v = project(d,A,B,C)
    safe = project(d,A,B,h)
    # Normal equations under clipping-free affine calibration.
    assert np.allclose(row(w*(v-z)), 0., atol=1e-10)
    assert np.allclose(row(w*d*(v-z)), 0., atol=1e-10)
    assert (row(w*(v-z)**2) <= row(w*(base-z)**2)+1e-12).all()
    assert (error(safe,P,Q) <= error(.5,P,Q)+1e-12).all()
    b = x[:, 1] - a
    return dict(prior=error(.5,P,Q), archive=error(base,P,Q),
                knows_a=error(b/M1[:, None],P,Q), affine=error(v,P,Q),
                bound=error(safe,P,Q), equal=error(project(d,A,B,g),P,Q),
                spread=C-.5*B**2, reverse=(A<.5*B).astype(float),
                variance=row(w*d**2*(1.-np.abs(d))))


def compressed(q0, q1):
    """Minimum-mass price histogram giving each disagreement interval its length."""
    v, edges = np.unique(np.r_[q0, q1], return_inverse=True)
    starts, ends = edges.reshape(2, -1)
    # Starting lengths v_j-v_0 satisfy all the constraints. Every cycle has
    # weight <= 0. Bellman-Ford with reversed signs finds the minimal solution.
    u = np.zeros(len(v))
    for _ in range(len(v)):
        old = u.copy()
        np.maximum.at(u, ends, old[starts] + (q1-q0))
        np.maximum.at(u, starts, old[ends] + (q0-q1))
        np.maximum.accumulate(u, out=u)
    # Uniform density on each nonempty cell with these masses suffices.
    assert np.allclose(u[ends]-u[starts], q1-q0, rtol=1.e-11, atol=1.e-13)
    weights = np.diff(u)
    assert np.all(weights>=0)
    # Baseline: just discard all prices where nobody ever disagrees.
    covered = np.zeros(len(v)-1,bool)
    for i, j in zip(starts,ends):
        covered[min(i,j):max(i,j)] = True
    union = np.diff(v)[covered].sum()
    assert u[-1]<=union+1e-12
    assert u[-1]+1e-12 >= np.abs(q1-q0).max()
    return v, weights, union


def sample(keys, P, Q, d, k, width):
    """Same first decisions for payment, repeated choices and binary-only tests."""
    m, j = P.shape
    count = np.empty((m, 2, j), np.int64)
    change = np.empty_like(count)
    again = np.empty_like(count)
    for i, key in enumerate(keys):
        rng = np.random.default_rng([key, 801722, k])
        count[i, 0] = rng.multinomial(k, P[i])
        count[i, 1] = rng.multinomial(k, Q[i])
        # Both judges face one exogenous cost from the law under test.
        # On a disagreement they would have differed in the direction sign(d).
        prob = np.abs(d[i])/width[i] if width[i]>0 else np.zeros_like(d[i])
        assert prob.max() < 1.+1.e-10
        change[i] = rng.binomial(count[i], prob.clip(max=1.))
        again[i] = rng.binomial(change[i], prob.clip(max=1.))
    first = change * width[:,None,None] / k
    bank = first.sum(axis=1)
    A = row(first[:,0] * np.sign(d))
    B = row(bank * np.sign(d))
    C = row(bank * np.abs(d))
    rep = row(again.sum(axis=1)) * width**2 / k
    u, g = second(d, row(bank*(d>0)), row(bank*(d<0)))
    vals = dict(bid=project(d,A,B,C), repeat=project(d,A,B,rep),
                bound=project(d,A,B,u), equal=project(d,A,B,g))
    # Stronger information: observe pooled classes or even link classes to roles.
    classes = count.sum(axis=1)
    pooled = classes/k
    mean = row(pooled*d)
    moment = row(pooled*d*d)
    vals['pooled'] = project(d,A+(mean-B)/2,mean,moment)
    vals['linked'] = project(d,row(count[:,0]*d)/k,mean,moment)
    vals['direct'] = (count[:,0]+.5)/(classes+1.)
    rec = {name:error(y,P,Q) for name,y in vals.items()}
    true = row((P+Q)*d**2)
    rec.update(variance_cut=row((P+Q)*d*d*(width[:,None]-np.abs(d)))*width/k,
               bid_err=(C-true)**2, repeat_err=(rep-true)**2,
               repeated_flat=(rep <= .5*B**2+1e-14).astype(float),
               bid_flat=(C <= .5*B**2+1e-14).astype(float))
    return rec


def panel(keys, cases, teacher):
    laws = []
    measured = []
    for tag in cases:
        # Same settings, schedules, seeds and positions as the initial study.
        p,q,r,a,s,kind,u,v,opt,x,*_ = benchmarks(keys, rates=np.array([0.,1.,5.]), **CASES[tag])
        raw = exact(p,q,r,a,x,opt)
        for name,pred in teacher(x).items():
            raw[name] = error(pred,p,q)
        laws.append(pd.DataFrame(dict(key=keys,case=tag,**raw)))
        for b, c in zip(x[:8,0], x[:8,1]):
            crosscheck(b,c)
        widths = np.array([(mass.sum(),U) for _,mass,U in map(compressed,x[:,0],x[:,1])])
        kind = dict(uniform=np.ones(len(keys)), union=widths[:,1], packed=widths[:,0])
        for lab,width in kind.items():
            for k in COUNTS:
                vals = sample(keys,p,q,x[:,1]-x[:,0],k,width)
                measured.append(pd.DataFrame(dict(key=keys,case=tag,law=lab,k=k,width=width,**vals)))
    return pd.concat(laws,ignore_index=True),pd.concat(measured,ignore_index=True)


def crosscheck(q0, q1):
    # Solve the same moment constraints as an ordinary LP on price cells.
    v, mass, union = compressed(q0,q1)
    left, right = np.minimum(q0,q1), np.maximum(q0,q1)
    cells = ((left[:,None] <= v[:-1]) & (right[:,None] >= v[1:])).astype(float)
    assert np.allclose(cells @ mass, right-left, atol=1.e-12)
    if not len(mass):
        return
    # HiGHS is called only on tiny checks and never provides feedback.
    rp = linprog(np.ones(len(mass)), A_eq=cells, b_eq=right-left, method="highs")
    assert rp.success and abs(mass.sum()-rp.fun)<1.e-7


def counterexample():
    def world(n):
        # Anonymous paired binary outcomes by role on the uniform probe.
        d = [Fraction(i,10) for i in (-3,-1,0,1,3)]
        pairs = []
        for p in n:
            cell = [Fraction(0)]*4
            for b,w in zip(d,p):
                z = Fraction(1,2)
                for j,r in enumerate([z+min(0,b),-min(0,b),max(0,b),z-max(0,b)]):
                    cell[j] += Fraction(w,20)*r
            pairs.append(cell)
        C = sum(Fraction(x+y,20)*v*v for x,y,v in zip(*n,d))
        return pairs,C
    p,C = world([[4]*5,[6,4,4,4,2]])
    q,T = world([[5,1,8,1,5],[7,1,8,1,3]])
    assert p==q and C==Fraction(80,1000) and T==Fraction(92,1000)
    # Exact graph example with common high probability on the overlap.
    _,mass,_ = compressed(np.array([0.,.4]),np.array([.6,1.]))
    assert abs(mass.sum()-.6)<1.e-12


FRESH = np.arange(151101,151613)
CHECK = ('long','one','split','blur')


def ablation(laws, data):
    """Frozen family. Lower error is better. Paired over worlds."""
    def a(tag):
        v = laws[laws.case==tag].set_index('key').sort_index()
        assert np.array_equal(v.index,FRESH)
        return v
    def b(tag='long',k=256,model='packed'):
        v = data[(data.case==tag)&(data.k==k)&(data.law==model)].set_index('key').sort_index()
        assert np.array_equal(v.index,FRESH)
        return v
    n = b()
    z = b('split',64)
    tests = [
        ('focus', b(model='uniform').bid-n.bid, .006),
        ('overlap', b(model='union').bid-n.bid, .0001),
        ('repeat', n['repeat']-n.bid, .0006),
        ('size', n.equal-n.bid, .00005),
        ('binary', n['bound']-n.bid, .00005),
        ('counts', n.direct-n.bid, .001),
        ('linked', n.bid-n.linked, .001),
        ('learned', n.bid-a('long').trees, .001),
        ('reverse', b('split').bid-b('split').direct, .002),
        ('small', z.bid-z['bound'], .0005),
        ('weak', b('blur').bid-a('blur').prior, .001),
        ('offset', a('one').archive-a('one').affine, .012),
    ]
    rows=[]
    for name,delta,target in tests:
        n = len(delta)
        assert n==len(FRESH) and np.all(np.isfinite(delta))
        half = student.isf(.025/len(tests),n-1)*delta.std(ddof=1)/np.sqrt(n)
        mu = delta.mean()
        rows.append(dict(test=name,n=n,mean=mu,low=mu-half,high=mu+half,
                         target=target,clear=int(mu-half>target)))
    return pd.DataFrame(rows)


def store(out,keys,cases,teacher,prospective):
    folder = Path(out)
    folder.mkdir(exist_ok=True,parents=True)
    a,b = panel(keys,cases,teacher)
    def save(data,name):
        data.to_csv(folder/(name+'.csv'),index=False,float_format='%.10g',lineterminator='\n')
    prefix = '' if prospective else 'old_'
    for name,data,cols in [('exact',a,['case']),('sample',b,['case','law','k'])]:
        save(data.drop(columns=['key']).groupby(cols).mean().reset_index(),prefix+name)
    if prospective:
        # Keep per-world inputs of all tests. Other arms regenerate from keys.
        save(a,'worlds')
        rows = b[((b.k==256)&b.case.isin(['long','split','blur']))|((b.k==64)&(b.case=='split'))]
        rows = rows[(rows.law=='packed')|(rows.case=='long')]
        save(rows,'paired')
        res = ablation(a,b)
        save(res,'tests')
        print(res.round(7).to_string(index=False))


if __name__=='__main__':
    import numba
    numba.set_num_threads(1)
    counterexample()
    teacher = fit_panel(np.arange(200,520))
    stage = sys.argv[2] if len(sys.argv)>2 else "old"
    if stage not in ("old","test","both"):
        raise ValueError(stage)
    if stage in ('old','both'):
        store(sys.argv[1],OLD,tuple(CASES),teacher,False)
    if stage in ('test','both'):
        store(sys.argv[1],FRESH,CHECK,teacher,True)
