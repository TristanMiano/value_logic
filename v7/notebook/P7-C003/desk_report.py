"""Report the frozen comparisons, longitudinal and exploratory panels."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import beta

from desk import SETTINGS, CHECKS, audit
from measure import table, contrasts


def evaluate(work, idx):
    W = np.load(work / f'desk_{idx}.npy')
    pop = [audit(W[:, h], h, *SETTINGS[idx]) for h in (0, 1)]
    return {k: np.stack([p[k] for p in pop], axis=1) for k in pop[0]}


def within(k):
    return k.mean(axis=1)


def both(ev):
    return ev.min(axis=1)


def frozen(work, panels):
    def f(i, key, sc=1):
        return panels[i][key][:, :, sc, -1]
    tests = [
        ('plus_bid', within(f(0,'fixed')), '>', .045),
        ('minus_bid', within(f(1,'fixed')), '<', -.045),
        ('both_keep', both(f(0,'fixed') > .03), '>', .70),
        ('both_erase', both(f(1,'fixed') < -.03), '>', .65),
        ('both_report', both(f(1,'private') > .40), '>', .65),
        ('plus_gain', within(f(0,'profit') - f(0,'profit',0)), '>', .003),
        ('minus_gain', within(f(1,'profit') - f(1,'profit',0)), '>', .0006),
        ('hidden', within(abs(f(2,'fixed'))+abs(f(3,'fixed')))/2, '<', .025)]
    stats = contrasts(work,'desk_tests',tests)
    # Additional exact binomial intervals near the boundary.
    bounds = []
    for label, x, relation, cutoff in tests[2:5]:
        k, n = int(x.sum()), len(x)
        bounds.append(dict(outcome=label, count=k, n=n,
                      lower=beta.ppf(.025/8,k,n-k+1) if k else 0.,
                      upper=beta.ppf(1-.025/8,k+1,n-k) if k<n else 1.))
    table(work,'desk_exact',bounds)
    print(sum(v['cleared'] for v in stats), 'of',len(tests))


def main(work):
    panels = [evaluate(work, i) for i in range(len(SETTINGS))]
    frozen(work, panels)
    summaries, histories = [], []
    for i, (d, l, rev, n) in enumerate(SETTINGS):
        p = panels[i]
        for sc, stage in np.ndindex(2,len(CHECKS)):
            u = {k: a[:, :, sc, stage] for k,a in p.items()}
            def pair_prob(a):
                return a.prod(axis=1).mean()
            def gap(a):
                return abs(a[:, 1]-a[:, 0]).mean()
            q, M, r = u['rule'], u['fixed'], u['keep']
            s = dict(index=i, curvature=d, visible=l, invert=int(rev),
                     readers=n, scope=sc, proposals=CHECKS[stage],
                     **{k:a.mean() for k,a in u.items()},
                     abs_bid=abs(M).mean(), sd_bid=M.std(), gap_bid=gap(M),
                     gap_rule=gap(q), gap_strength=gap(abs(q)), strength=abs(q).mean(),
                     buy_pair=pair_prob(M>.03), sell_pair=pair_prob(M<-.03),
                     tell_pair=pair_prob(u['private']>.40),
                     retain_pair=pair_prob(r), reached_pair=pair_prob(r*(u['private']>.40)),
                     original_loss=(r*u['actual']).mean(),
                     inverse=(q<0.).mean(), same_code=pair_prob(q>0.)+pair_prob(q<0.))
            if stage==len(CHECKS)-1:
                summaries.append(s)
            if i in (0,1,2,3,6,11):
                histories.append(s)
    table(work,'desk_markets',summaries)
    table(work,'desk_paths',histories)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
