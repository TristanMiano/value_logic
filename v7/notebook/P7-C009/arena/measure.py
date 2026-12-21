"""Frozen prospective arena block. See plan.md before using new seeds."""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))
from common import table, grade, child, save_means, stamp, check_finite
from cardgame import (CARDS, TURNS, SCHOOLS, OWNERS, JUDGES, LAWS, FEES, best,
                      script_gains, teachings, train, tree, offer)

REPS = 16
CLASSES = 512
GAMES = 64
PRACTICE = 4096
FEE = .012
VETO = .0125
TRIALS = 16384


def draw(seed, *k):
    return np.random.default_rng(child(seed, 971, *k))


def schools(seed, family, j):
    law = LAWS[family]
    # Histories for the two clients have independent students and deployments.
    g = draw(seed, 1, j)
    good = train(g, law, (REPS, 2, CLASSES))
    rates = teachings(law)
    p = script_gains(law).T
    truth = p[:, :1]*rates + p[:, 1:]*(1.-rates)
    prob = np.where(good, p[None, :, None, :1], p[None, :, None, 1:])
    wins = g.binomial(GAMES, prob).sum(2)
    n = CLASSES*GAMES
    rows, chosen, gain = [], [], []
    for k in (4, 5):
        pick = offer(wins[..., :k], FEES[:k], n)
        chosen.append(pick)
        earned = truth[np.arange(2), pick]-FEES[pick]
        gain.append(earned-truth[:, 1])
        for i, owner in enumerate(OWNERS):
            for t, name in enumerate(SCHOOLS[:k]):
                rows.append(dict(seed=seed, family=family, owner=owner, menu=k, school=name,
                    enrolled=(pick[:, i] == t).mean(), classified=good[:, i, :, t].mean(),
                    predicted=rates[t], accuracy=truth[i, t], realized=wins[:, i, t].mean()/n,
                    net=earned[:, i].mean(), gain_over_K=gain[-1][:, i].mean()))
    first, second = chosen
    freq = good.mean(axis=(0, 1, 2))
    if family == 'high':
        tests = [freq[3]-freq[1], freq[3]-freq[2], freq[4]-freq[3],
                 (first == 3).all(1).mean(), (second == 4).all(1).mean(), gain[0].mean()]
    else:
        tests = [freq[2]-freq[3], (first == 2).all(1).mean()]
    return rows, tests


def offered(rule, r, est, turns, store, g):
    key, value, dist = tree(rule, r, est, turns)
    if key not in store:
        store[key] = g.binomial(PRACTICE, value)
    return store[key], value, dist


def step(g, r, est, turns):
    store = {}
    records = [offered(rule, r, est, turns, store, g) for rule in JUDGES]
    m, val, _ = zip(*records)
    return np.stack(m, 1), np.stack(val, 1), records[1][2]


def residual(g, r, est, dist):
    # Columns of a two-client table indexed by residual size, conditional on
    # choosing E. Count no veto if the judge already orders individual inspection.
    out = np.zeros((2, 9))
    for n, w in dist:
        base = tree('E1', r, est, 1, n)[0]
        # E's action is independent of the original deck size, but the
        # consequence of E on this player's rival uses 128 throughout.
        if not base[0][2]:
            continue
        q = n//2
        single = np.array([2/n, 1.-(1+(n-1)**2)/(n*CARDS)])
        split = np.array([(1+r)/n,
                  1.-(n-r*2*q*(n-q)/n)/CARDS])
        a, b = g.binomial(TRIALS, [single, split])
        expected = (a-b)/TRIALS
        gain = single-split
        veto = expected > VETO
        auto = expected > VETO/2
        out += w*np.stack([veto, veto*(gain-VETO), gain-VETO, np.maximum(0,gain-VETO),
                          auto, auto*(gain-VETO/2), expected, gain, np.ones(2)], 1)
    return out


def machine(seed):
    g = draw(seed, 2)
    law = LAWS['high']
    grip = train(g, law, (REPS,), schools=[2])[:, 1]
    rs = np.where(grip, *law)
    estimates = g.binomial(512, rs)/512.
    scores = []
    rows, cases = [], []
    for rep, (r, est) in enumerate(zip(rs, estimates)):
        p = draw(seed, 3, rep)
        pay, truth, dist = step(p, r, est, TURNS)
        short, now, _ = step(p, r, est, 1)
        extra = residual(draw(seed, 4, rep), r, est, dist)
        pair = np.array([0., FEE])
        take = offer(pay[:, :2], pair, PRACTICE)
        brief = offer(short[:, :2], pair, PRACTICE)
        deep = offer(pay[:, :3], np.array([0., FEE, .006]), PRACTICE)
        menu = [0, 1, 3, 4]
        cheaper = np.array(menu)[offer(pay[:, menu], np.array([0., FEE, .004, .004]), PRACTICE)]
        gain = truth[:, 1]-truth[:, 0]
        achieved = take*(gain-FEE)
        ending = now[:, 1]-now[:, 0]
        joint = take*extra[:, 0]
        old = (pay[:, 1]-pay[:, 0])/PRACTICE
        # Predicted earlier from the calibration panel alone. This uses no
        # pricing trials. A disputed estimate of a service is allowed.
        forecast = tree('E1', est, est)[1]-tree('K1', est, est)[1]
        mismatch = abs(forecast.clip(-.25,.25)-old.clip(-.25,.25))/.5
        for i, who in enumerate(OWNERS):
            rows.append(dict(seed=seed, owner=who, good=grip[rep],
                reliability=r, estimate=est, take=take[i], short=brief[i], pay=old[i],
                forecast=forecast[i], sign=(forecast[i] > FEE) == take[i],
                mismatch=mismatch[i], never=2*(old[i].clip(-.25,.25)+.25),
                always=2*(.25-old[i].clip(-.25,.25)),
                default=truth[i, 0], gain=gain[i], net=achieved[i],
                shorter=ending[i], sacrifice=-ending[i]*take[i], correction=joint[i],
                veto=extra[i, 0], value=extra[i, 1], blanket=extra[i, 2], best=extra[i, 3],
                auto=extra[i, 4], saving=extra[i, 5], assigned=extra[i, 7],
                deeper=deep[i] == 2, still_E=deep[i] == 1,
                E_with_copy=cheaper[i] == 1, copy=cheaper[i] == 3, finish=cheaper[i] == 4))
        scores.append([take[0], take[0]-brief[0], brief[1], achieved[0],
                       -ending[0]*take[0], joint[0], joint[0]-joint[1],
                       take[0]-(deep[0] == 1), take[0]-(cheaper[0] == 1), mismatch[0]])
        cases.append(np.r_[r, est, truth.ravel(), pay.ravel(), short.ravel(), extra.ravel()])
    return rows, np.mean(scores, 0), np.stack(cases)


def arena(out, first=420000, count=128):
    seeds = np.arange(first, first+count)
    summaries, students, owners, histories = [], [], [], []
    for seed in seeds:
        h, a = schools(seed, 'high', 0)
        l, b = schools(seed, 'low', 1)
        students.extend(h+l)
        rows, z, cases = machine(seed)
        owners.extend(rows)
        histories.append(cases)
        summaries.append([a[0], a[1], b[0], a[2], a[3], b[1], a[4], a[5], *z])
    save_means(out, 'buyers', owners, ('owner',))
    save_means(out, 'ports', owners, ('owner', 'good'))
    save_means(out, 'schools', students, ('family','owner','menu','school'))
    labels = ('broad other cross proof ask change compete learn hire shorten keep win '
              'sacrifice veto reversal extend copy price').split()
    boundaries = [.40,.09,.10,.13,.60,.35,.70,.030,.80,.73,.95,.045,
                  .00075,.25,.23,.60,.75,.035]
    x = np.array(summaries)
    check_finite(x, histories)
    assert x.shape == (count, len(labels)) == (count, len(boundaries))
    stamp(out, 'assigned', seeds=seeds, history=np.stack(histories))
    grade(out,'tests',[(tag,col,'<' if tag=='price' else '>',cut)
                       for tag,col,cut in zip(labels,x.T,boundaries)],keys=seeds)


if __name__ == '__main__':
    arena(Path(sys.argv[1]))
