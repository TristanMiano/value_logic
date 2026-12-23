"""Paired transmission contests with physical and transported changes."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy.special import ndtr
from scipy.stats import t as student

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ledgers import School, history, input_features, qscore, judge

KEYS = np.arange(880301, 880421).reshape(40, 3)
MIRROR = School(weight=.4, link=-1.)
C = .625


def rows(g):
    return g[..., :4], g[..., 4:].reshape(*g.shape[:-1], 8, 6)


def rewrite(g):
    """All incoming weights on the three visible fields, including the skip."""
    out = g.copy()
    for t in rows(out):
        t[..., 2] += 2*C*t[..., 1]
        t[..., 1] *= -1.
    return out


def coordinates(e, basis, flip=False):
    """Represent a change in local coordinates (H - basis*p, p) in (H,p)."""
    out = e.copy()
    for t in rows(out):
        if flip:
            t[..., 1] *= -1.
        t[..., 2] -= basis*t[..., 1]
    return out


def score(x, g):
    """Return candidates by pairs of contracts. g is candidate by 52."""
    flat = x.reshape(-1,4)
    direct, h = rows(g)
    w = h.reshape(-1,6)
    units = np.tanh(w[:,:4] @ flat.T + w[:,4,None])
    units *= w[:,5,None]
    result = direct @ flat.T + units.reshape(len(g),8,-1).sum(1)
    return result.reshape(len(g), len(x), 2)


def margin(y):
    return y[...,1] - y[...,0]


def reflected(x):
    out = x.copy()
    out[...,1] = 2*C*x[...,2] - x[...,1]
    return out


def share(a,b):
    """Fraction from implementation a in a one-sixth quota, including ties."""
    z = np.r_[a,b]
    n = len(z)//6
    cut = np.partition(z, -n)[-n]
    fill = (n - np.count_nonzero(z>cut))/np.count_nonzero(z==cut)
    return (np.count_nonzero(a>cut) + np.count_nonzero(a==cut)*fill)/n


def buys(g):
    """Read the response to a signed dose on the direct help coefficient."""
    x = input_features(np.array([[[.125,.15,.5,0.], [.125,.35,.5,0.]]]), MIRROR)
    det = []
    for adapter in (True, False):
        h = g if adapter else rewrite(g)
        t = reflected(x) if adapter else x
        test = np.tile(h, (2,1))
        test[:,1] += [-.25,.25]
        contrast = margin(score(t, test))[:,0]
        result = np.sign(contrast)
        if result.prod() < 0:
            assert (result[1] < 0) == adapter
            det.append(1)
        else:
            det.append(0)
    assert det[0] == det[1]
    return det[0]


def check(x, t, g, e):
    """Orthogonal and reverse couplings. Includes hidden nonlinearities."""
    a = score(t, g + e)
    b = score(x, rewrite(g) + e)
    # The same local mutation law in centered coordinates can be coupled
    # by a pure sign flip. At basis 2C the same flip exchanges outcomes.
    paired = score(t, g + coordinates(e,C))
    converted = score(x, rewrite(g) + coordinates(e,C,True))
    u = score(t, g + coordinates(e,2*C,True))
    v = score(x, rewrite(g) + coordinates(e,2*C,True))
    diff = np.array([abs(paired-converted).max(), abs(u-b).max(), abs(v-a).max()])
    assert diff.max() < 1.e-10
    assert np.array_equal(margin(paired)>0, margin(converted)>0)
    assert np.array_equal(margin(u)>0, margin(b)>0)
    assert np.array_equal(margin(v)>0, margin(a)>0)
    return diff.max()

def evaluate(block, key, g, sigma=.15, n=1536):
    rng = np.random.default_rng([key, 926173])
    u = rng.random((n,2,5))
    contracts = history(u, MIRROR)
    x = input_features(contracts, MIRROR)
    t = reflected(x)
    h = x[...,1]-C*x[...,2]
    dt, dh = margin(x[...,2]), margin(h)
    side = dt*dh
    money = margin(qscore(contracts,.4))
    original = margin(qscore(history(u,School(weight=.4)),.4))
    accuracy = np.mean((margin(judge(x,g))>0) == (original>0))
    base = judge(t,g)
    assert np.max(abs(base - judge(x,rewrite(g)))) < 1.e-10
    assert np.max(abs(base - score(t,g[None])[0])) < 1.e-10
    assert np.max(abs(rewrite(rewrite(g))-g)) < 1.e-10
    assert np.max(abs(reflected(t)-x)) < 1.e-10
    d = margin(base)
    target = money>0
    winner = d>0
    e = sigma*rng.standard_normal((96,len(g)))
    changed = check(x, t, g, e)
    aa = margin(score(t,g+e))>0
    bb = margin(score(x,rewrite(g)+e))>0
    # Exact expectancy for direct mutations alone.
    va = np.sum((t[:,1]-t[:,0])**2,axis=1)
    vb = np.sum((x[:,1]-x[:,0])**2,axis=1)
    assert np.max(abs((va-vb)+4*C*side)) < 1.e-12
    a = ndtr(d/(sigma*np.sqrt(va)))
    b = ndtr(d/(sigma*np.sqrt(vb)))
    assert np.max(abs(a[dt==0]-b[dt==0])) < 1.e-10
    out = []
    for pattern, mask in [('aligned',side>0), ('opposed',side<0), ('shared',dt==0),
                          ('whole',np.ones(n,dtype=bool))]:
        assert mask.any()
        # Credit less the common contribution from always picking option zero.
        fee = money[mask]
        left, right = aa[:,mask],bb[:,mask]
        cash_l = left@fee
        cash_r = right@fee
        fraction = .5*(share(cash_l[:48],cash_r[48:])+share(cash_l[48:],cash_r[:48]))
        change = left.mean(0)-right.mean(0)
        difference = a[mask]-b[mask]
        row = dict(block=block, key=key, condition=pattern, n=mask.sum(),
                   original=accuracy, parent=np.mean(winner[mask]==target[mask]),
                   inspect=buys(g), error=changed,
                   parent_loss=np.mean(np.maximum(0.,fee)-winner[mask]*fee),
                   child_loss_a=np.mean(np.maximum(0.,fee))-cash_l.mean()/mask.sum(),
                   child_loss_b=np.mean(np.maximum(0.,fee))-cash_r.mean()/mask.sum(),
                   direct_hit=np.mean(np.sign(fee)*difference),
                   direct_gain=np.mean(fee*difference),
                   accuracy_a=np.mean(left==target[None,mask]),
                   accuracy_b=np.mean(right==target[None,mask]),
                   hit=np.mean(change*np.sign(fee)),
                   net=np.mean(change*fee),
                   stable=np.mean(change*np.sign(d[mask])), share=fraction)
        assert abs(row['net']-(row['child_loss_b']-row['child_loss_a'])) < 1.e-10
        out.append(row)
    return out


def criteria(summary):
    groups = {k:v.sort_values('block') for k,v in summary.groupby('condition')}
    a, b, c = groups['aligned'],groups['opposed'],groups['whole']
    checks = dict(original=c.original-.93,
                  aligned=a.hit-.002, opposed=-b.hit-.002,
                  receipts_a=a.net-.00002, receipts_b=-b.net-.00002,
                  quota_a=a.share-.51, quota_b=1.-b.share-.51,
                  overall_high=.00003-c.net, overall_low=c.net+.00003,
                  signed=c.inspect-.70)
    scores = []
    for name, x in checks.items():
        assert len(x) == 40
        size = student.isf(.025/len(checks),len(x)-1)*np.std(x,ddof=1)/np.sqrt(len(x))
        v = np.mean(x)
        scores.append(dict(test=name, blocks=len(x), margin=v, low=v-size, high=v+size,
                           clear=int(v-size>0.)))
    return pd.DataFrame(scores)


def main(stock, dest, sigma):
    dest.mkdir(exist_ok=True, parents=True)
    rows0 = []
    for block, ids in enumerate(KEYS):
        g = np.load(stock/('family_%d.npy' % ids[0])).astype(float)
        for i,k in enumerate(ids):
            rows0.extend(evaluate(block,k,g[i],sigma))
    all_scores = pd.DataFrame(rows0)
    block = all_scores.drop(columns='key').groupby(['block','condition'],as_index=False).mean()
    avg = block.drop(columns='block').groupby('condition',as_index=False).mean()
    tests = criteria(block)
    print(avg.round(7).T.to_string())
    print('Largest coupling difference', all_scores.error.max())
    if sigma == .15:
        print(tests.to_string(index=False))
    for name, frame in [('blocks',block), ('means',avg), ('tests',tests)]:
        if name=='tests' and sigma!=.15:
            continue
        frame.to_csv(dest/(name+'.csv'), index=False, float_format='%.11g',lineterminator='\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3]) if len(sys.argv)>3 else .15)
