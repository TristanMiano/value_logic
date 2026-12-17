"""Paid re-evaluation in held-out full games, with two opposed users."""
from pathlib import Path
import sys
import numpy as np
from graded import load, raw, earnings, TAGS, SCHEMES, GOALS, N, D, TEACHERS, STUDENTS
from summary import table, interval


def repair(archive, cut):
    # First cut complete games in each direction. Compare to the originally
    # purchased signal with orientation inferred from 256 single decisions.
    scores, scripts = raw(archive)
    train = scores[:,:,:,:N,:cut].mean(-2)
    valid = scores[:,:,:,:N,cut:].mean(-2)
    old = archive['vote'][None, :, :, :]
    base = scripts[:,0,None,None,cut:].mean(-2)
    new = np.sign(train[:,:,0]-train[:,:,1])
    use = np.where(new == 0, old, new)
    chosen = []
    for action in (old, use):
        hi = np.where(action > 0, valid[:,:,0], valid[:,:,1])
        lo = np.where(action < 0, valid[:,:,0], valid[:,:,1])
        chosen.append(np.stack([np.where(action==0,0.,hi-base),
                                np.where(action==0,0.,base-lo)],2))
    return np.stack(chosen,0), (use != old).mean(1)


def market(archive, cut, goal, fee, methods, who, other):
    """Users already see a pilot of equal cost for every offered service.
    The service fee is charged only on deployment. New prices need no refit.
    """
    score, script = raw(archive)
    # A standard offer controls play with the teacher's original sign.
    # A reversible offer supplies both orientations. The direct learner,
    # vector learner, and scripts supply actions only.
    v = score[..., goal]
    controls = script[..., goal]
    k = N + goal
    outside = [np.broadcast_to(c[:,None,:],(2,2,c.shape[1])) for c in controls.transpose(1,0,2)]
    # Compare the learner on the chosen objective. Both opposing agents
    # can either accept, reject or opt for existing services.
    results = []
    for sign in (1,-1):
        seat = int(sign < 0)
        alt = [v[:,:,seat,k]]
        if other == 'rich':
            alt += [v[:,:,seat,k+len(GOALS)*i] for i in (1,3)]
            alt.extend(outside[1:])
            alt += [v[:,:,r,j] for j in (0,1,2,3,4) for r in (0,1)]
        alt = np.stack([outside[0], *alt], axis=2)
        sale = np.stack([v[:,:,r,j] for j in methods
                         for r in ((0,1) if who == 'advice' else (0,))], axis=2)
        def offer(x):
            estimate = sign*x[...,:cut].mean(-1)
            future = sign*x[...,cut:].mean(-1)
            index = estimate.argmax(-1, keepdims=True)
            return tuple(np.take_along_axis(a,index,axis=-1)[...,0] for a in (estimate,future))
        expected, earned = offer(sale)
        standard, actual = offer(alt)
        results.append(np.stack([expected-standard, earned-actual], -1))
    cost = np.stack(results,2)
    bought = cost[...,0] > fee
    gains = cost[...,1] - fee
    return np.stack([bought.mean(2), bought.all(2), (gains>0).mean(2),
                     (gains>0).all(2), (gains*bought).mean(2), (bought != (gains>0)).mean(2),
                     cost[...,1].mean(2), cost[...,0].mean(2)],-1)


def analyze(work):
    rows, offers = [], []
    for n in (8,12):
        group = load(work, n, range(42,72), 2)
        for cut in (2,8,24):
            old, changed = zip(*(repair(v,cut) for v in group))
            # index, intervention, opponent, fit, orientation, tutor, goal
            curve = np.stack(old).mean((2,3))
            switch = np.stack(changed).mean(1)
            for i, tag in enumerate(TEACHERS):
                for j, goal in enumerate(GOALS):
                    pair = curve[:,:,:,i,j]
                    gap = pair[:,1].mean(1)-pair[:,0].mean(1)
                    rows.append(dict(nboard=n, pilot=cut, signal=tag, goal=goal,
                                     old_max=pair[:,0,0].mean(),old_min=pair[:,0,1].mean(),
                                     new_max=pair[:,1,0].mean(),new_min=pair[:,1,1].mean(),
                                     switched=switch[:,i,j].mean(), **interval(gap)))
            for case, actions in [('space',[11]),('process',[10]),('three',[9,10,11])]:
                for who in ('advice','control'):
                    for other in ('direct','rich'):
                        for j, fee in [(0,.05), (4,4.), (9,1.), (11,1.)]:
                            result = np.stack([market(v,cut,j,fee,actions,who,other) for v in group])
                            a = result.mean((0,1,2))
                            offers.append(dict(nboard=n, pilot=cut, goal=GOALS[j], fee=fee,
                                               sale=case, who=who, rival=other, demand=a[0],
                                               joint=a[1], ahead=a[2], joint_ahead=a[3],
                                               errors=a[5], earned=a[6], estimated=a[7],
                                               **interval(result[...,4].mean((1,2)))))
    table(work,'replay_choice',rows)
    table(work,'offers',offers)


if __name__ == '__main__':
    analyze(sys.argv[1])
