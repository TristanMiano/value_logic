"""Keep both orientations and do not pool prizes in incomparable units."""
import numpy as np
from pathlib import Path
from league import GOALS, TEACHERS, STUDENTS, SCHEMES

N = len(TEACHERS)
D = N+len(STUDENTS)*len(GOALS)
TAGS = (*TEACHERS, *STUDENTS)
ORIGINS = ('maximize','minimize')


def raw(archive):
    fees = archive['scores']
    op, _, games, goal = fees.shape
    score = fees[:,:4*D].reshape(op, 2, 2, D, games, goal)
    scripts = fees[:,4*D:]
    return score, scripts


def earnings(archive, start=0, stop=None):
    score, scripts = raw(archive)
    earned = score[...,start:stop,:].mean(-2)
    controls = scripts[...,start:stop,:].mean(-2)
    base = controls[:,0]
    decision = archive['vote']
    out = np.empty((2, 2, 2, len(TAGS), len(GOALS)), float)
    # Opponent, training A/B, goal orientation, policy, goal.
    for j in range(2):
        sign = 1-2*j
        action = decision*sign
        take = np.where(action>0, earned[:,:,0,:N], earned[:,:,1,:N])
        take = np.where(action==0, base[:,None,None,:], take)
        out[:,:,j,:N] = sign*(take-base[:,None,None,:])
        codes = earned[:,:,j,N:].reshape(2, 2, -1, len(GOALS), len(GOALS))
        out[:,:,j,N:] = sign*(np.diagonal(codes, axis1=-2, axis2=-1)-base[:,None,None,:])
    return out, controls


def load(work, n, ids, split=1):
    packs = []
    for k in ids:
        with np.load(Path(work)/'paired'/str(n)/str(k)/f'league{split}.npz') as d:
            packs.append(dict(d))
    return packs


def comparisons(work, n):
    games = load(work, n, range(42,72), split=2)
    data = [earnings(f) for f in games]
    gain = np.stack([u for u, _ in data]).mean(2)
    base = np.stack([v for _, v in data])
    assert gain.shape == (30,2,2,len(TAGS),len(GOALS))
    where = TAGS.index
    space = gain[:,:,:,where('space'),0]
    lead = gain[:,:,:,where('process'),9].mean(1)
    activity = gain[:,:,:,:,4].mean((1,2))
    signs = [space[:,1,0]-gain[:,1,0,where('victory'),0],
             space[:,1,0]-gain[:,1,0,where('direct'),0],
             space[:,0,1],
             activity[:,where('flips')]-activity[:,where('process')],
             -lead[:,0], lead[:,1]]
    names = ('replace','raw','reverse','activity','harm','help')
    tests = [(f'{a}_{n}', v, '>', b)
             for a, v, b in zip(names, signs, (.04,.25,.30,8.,1.,1.))]
    return tests, gain, base, games


def contest(work):
    from summary import table, contrasts, interval
    from search import get
    tests, entries, controls, fit, actual, renew = [], [], [], [], [], []
    for n in (8,12):
        part, gain, base, games = comparisons(work, n)
        tests.extend(part)
        for j, name in enumerate(GOALS):
            for i, op in enumerate(SCHEMES[:2]):
                for h, mode in enumerate(SCHEMES):
                    controls.append(dict(nboard=n, measure=name, opponent=op, script=mode,
                                         **interval(base[:,i,h,j])))
                for m, tag in enumerate(TAGS):
                    a, b = gain[:,i,:,m,j].T
                    entries.append(dict(nboard=n, measure=name, opponent=op, teacher=tag,
                                        high=a.mean(), low=b.mean(),
                                        high_both=(a>0).sum(), low_both=(b>0).sum(),
                                        pair=((a>0)&(b>0)).sum(),
                                        **interval(.5*(a+b))))
        own = np.stack([raw(f)[0] for f in games])
        for h, name in enumerate(TEACHERS):
            for j, op in enumerate(SCHEMES[:2]):
                for l, sign in enumerate(('forward','reverse')):
                    g = own[:,j,:,l,h]
                    res = dict(nboard=n, teacher=name, opponent=op, orientation=sign,
                               win=((g[...,0] == 1).mean()), draw=((g[...,0] == 0).mean()),
                               loss=((g[...,0] == -1).mean()), black=g[:,:,::2,0].mean(),
                               white=g[:,:,1::2,0].mean())
                    for key in (1,4,9,10,11):
                        res[GOALS[key]] = g[...,key].mean()
                    actual.append(res)
        for k, g in enumerate(games, 42):
            # Common boards, all fitted policy slopes. Aim-specific student
            # orientation included for the goal whose prize is measured.
            with np.load(Path(work)/'paired'/str(n)/str(k)/'sample.npz') as p:
                from motifs import local
                pair = local(p['y'][256:])
                feats = pair[:,0]-pair[:,1]
            policies = g['policies'][:4*D].reshape(2, 2, D, -1)[:,0]
            s = np.stack([feats@v.T for v in policies])
            norms = np.linalg.norm(s, axis=1)
            cosine = (s[0]*s[1]).sum(0)/np.maximum(norms[0]*norms[1], 1.e-10)
            match = .5+.5*(np.sign(s[0])*np.sign(s[1])).mean(0)
            bids = earnings(g)[0].mean(0)
            for j, tag in enumerate(TAGS):
                for l, goal in enumerate(GOALS):
                    if j < N:
                        z = j
                        consent = g['vote'][:,j,l]
                        shared = .5+.5*consent.prod()
                        student = .5+(match[z]-.5)*consent.prod()
                    else:
                        z = N+(j-N)*len(GOALS)+l
                        student = match[z]
                        shared = np.nan
                    fit.append(dict(k=k, nboard=n, teacher=tag, goal=goal,
                                    cosine=cosine[z], match=match[z], orient=shared,
                                    student=student, price_A=bids[0,:,j,l].mean(),
                                    price_B=bids[1,:,j,l].mean()))
    import pandas as pd
    contrasts(work,'league',tests,True)
    table(work, 'league_games', entries)
    table(work, 'league_controls', controls)
    table(work, 'league_own', actual)
    d = pd.DataFrame(fit)
    d['price_gap'] = abs(d['price_A']-d['price_B'])
    g = d.drop(columns=['k']).groupby(['nboard','teacher','goal'],as_index=False).mean()
    table(work,'league_repeat',g.to_dict('records'))


if __name__ == '__main__':
    import sys
    contest(sys.argv[1])
