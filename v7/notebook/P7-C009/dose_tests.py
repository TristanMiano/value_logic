"""P7-C009. Anonymous population test, one shot per independently fitted unit."""
from pathlib import Path
import sys
import numpy as np
from doses import POP, SETTINGS, L, N, D, Z
from common import table, interval, check_finite

CUTS = ((.45, 'actor', .32), (.20, 'actor', .05), (.20, 'actor', .32),
        (.08, 'actor', .32), (.20, 'sign', .32), (.20, 'contrast', .32),
        (.45, 'actor', 'old'))
METRICS = ('r', 's', 'r2', 's2', 'rs', 'disagreement')
FAMILY = 4*(len(METRICS)+3)


def terms(x, t, yes):
    # Subtract a step at zero from each binary observation to reduce variance.
    # Randomization probabilities 1/3 for each dose, independently across roles.
    d = yes*1.-(x>0)
    b = (L/(2*Z))*3*t*d
    c = -(L/Z**2)*np.where(t==0,-6,3)*x*d
    p = (L**2/(4*Z**2))*9*t.prod(1)*(yes.all(1)*1.-(x>0).all(1))
    return np.stack([*b.T,*c.T,p,c.sum(-1)-2*p],1)


def audit(x, yes, group):
    return [(yes[:,j]!=(x[:,j]>0))[group==j+1] for j in (0,1)]+[
        (yes.all(1)!=(x>0).all(1))[group==3]]


def limits(edge):
    r,s,rs = edge
    k = 4*D
    mean = k/(2*Z)
    second = k*(N+D)/Z**2
    joint = k*k/(4*Z**2)
    return [mean*r, mean*s, second*r, second*s, joint*rs,
            second*(r+s)+2*joint*rs]


def evaluate(out):
    with np.load(out/'scratch/pulse.npz') as f:
        x,t,pre,post,group = [f[key] for key in ('x','t','pre','post','group')]
        keys = f['seeds']
    assert len(np.unique(keys)) == len(keys)
    base = group == 0
    assert np.array_equal(post[:,0], post[:,-1])
    rows, diagnostic, blocks = [], [], []
    for rate, rule, fee in CUTS:
        j = SETTINGS.index((rate,rule))
        for h, task in enumerate(POP[:-1]):
            yes = post[:,h,j] > (pre if fee == 'old' else fee)
            v = terms(x[base],t[base],yes[base])
            check_finite(v)
            bad = audit(x,yes,group)
            ivs = [interval(z,FAMILY,True) for z in bad]
            digs = limits([z['upper'] for z in ivs])
            desc = dict(population=task,rate=rate,rule=rule,fee=fee)
            for name, z in zip(('d','j','joint'),ivs):
                diagnostic.append(dict(**desc,component=name,**z))
            if (rate,rule,fee)==CUTS[0]:
                for num, grp in enumerate(np.array_split(v, min(256,len(v)))):
                    blocks.append(dict(population=task,block=num,n=len(grp),
                                       **dict(zip(METRICS,grp.mean(0)))))
            for num, key in enumerate(METRICS):
                iv = interval(v[:,num], FAMILY)
                bias = digs[num]
                rows.append(dict(**desc,metric=key,**iv,allowance=bias,lo=iv['lower']-bias,
                                 hi=iv['upper']+bias))
    table(out,'dose_calibration',diagnostic)
    table(out,'dose_estimates',rows)
    table(out,'dose_blocks',blocks)
    # Predeclared scoped targets, primary fee and update only. Family includes
    # every response, second moment and band count driving those intervals.
    tests = []
    def demand(population,metric,direction,threshold):
        a = next(y for y in rows if y['population']==population and y['metric']==metric)
        past = a['hi']<threshold if direction=='<' else a['lo']>threshold
        tests.append(dict(**a,direction=direction,threshold=threshold,cleared=int(past)))
    demand('same','rs','>',.04)
    demand('split','rs','<',-.04)
    demand('same','disagreement','<',.06)
    demand('split','disagreement','>',.22)
    demand('zero','disagreement','<',.05)
    demand('outer','disagreement','>',.025)
    demand('outer','disagreement','<',.13)
    demand('outer','s2','>',.05)
    demand('outer','r2','<',.025)
    table(out,'dose_primary',tests)
    print('primary',sum(r['cleared'] for r in tests),'/',len(tests))
    # Commitment for the longitudinal forecast. Preserve inferred signs only.
    rules = []
    for pop in POP[:-1]:
        c = next(y for y in rows if y['population']==pop and y['metric']=='rs')
        instruction = 1 if c['lo']>.02 else (-1 if c['hi']<-.02 else 0)
        rules.append(dict(population=pop,transfer=instruction))
    table(out,'dose_rules',rules)
    print('forecast',rules)


if __name__ == '__main__':
    evaluate(Path(sys.argv[1]))
