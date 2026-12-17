"""How often do both opponents prefer the same costly lesson?"""
from pathlib import Path
from summary import table, interval
from graded import earnings, GOALS, TAGS, TEACHERS, load, N
import numpy as np
import sys


def choose(group, cut=16):
    # Payoffs natural to each job. Choose before the preferred sign is known.
    # Use one independently trained panel to choose, the other for deployment.
    before, after = [], []
    for bundle in group:
        before.append(earnings(bundle,0,cut)[0])
        after.append(earnings(bundle,cut)[0])
    # index, opponent, teacher fit, sign, teacher, goal. Pair across A/B.
    pre = np.stack(before)
    post = np.stack(after).copy()[:,:,::-1]
    return pre, post


def actions(pre, menu):
    # Exact ties broken in favor of the earlier menu item. Compare both signs.
    ix = np.asarray(menu)
    candidates = np.take(pre, ix, axis=-2)
    best = ix[candidates.argmax(-2)]
    common = ix[candidates.mean(axis=3).argmax(-2)]
    minmax = ix[candidates.min(axis=3).argmax(-2)]
    fixed = np.full_like(common, TEACHERS.index('victory'))
    return best, common, minmax, fixed


def grab(post, indicator):
    key = indicator if indicator.ndim == 5 else indicator[:,:,:,None,:]
    return np.take_along_axis(post, key[...,None,:], axis=-2).squeeze(-2)


def analyze(work):
    out, by = [], []
    for n in (8,12):
        pre, post = choose(load(work, n, range(42,72),2))
        for label, menu in [('signals',range(N)),('plus',range(len(TAGS))),
                            ('other',[j for j, name in enumerate(TEACHERS)
                                      if name not in ('victory','margin','corner','border','flips','swing')])]:
            best, mean, worst, fixed = actions(pre,menu)
            per, one, safe, win = [grab(post,p) for p in [best,mean,worst,fixed]]
            agree = best[:,:,:,0] == best[:,:,:,1]
            for i, goal in enumerate(GOALS):
                average = per[...,i].mean((1,2,3))
                hit = (one[...,i]>0).all(-1)
                out.append(dict(nboard=n,menu=label,goal=goal,same=agree[...,i].mean(),
                                both=hit.mean(),common=one[...,i].mean(),
                                dedicated=average.mean(),safe=safe[...,i].mean(),
                                victory=win[...,i].mean(),**interval(
                                    one[...,i].mean((1,2,3))-average)))
                if label=='signals':
                    for j,name in enumerate(TEACHERS):
                        x = (mean[...,i] == j)
                        flag = (best[...,i] == j)
                        by.append(dict(nboard=n,goal=goal,teacher=name,
                                       shared=x.mean(), max=flag[...,0].mean(), min=flag[...,1].mean(),
                                       pair=flag.all(-1).mean(),
                                       both_better=(post[...,j,i]>0).all(-1).mean(),
                                       both_vs_direct=(post[...,j,i]>post[...,N,i]).all(-1).mean()))
    table(work,'adopt',out)
    table(work,'pick',by)


if __name__ == '__main__':
    analyze(Path(sys.argv[1]))
