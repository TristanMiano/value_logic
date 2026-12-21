"""P7-C009 study 2. Build the agents, audit beliefs, seal private forecasts.

Uses independent histories of personal and delegated outcomes. Selectors are
fitted on assigned appointments and actual consequences, never on the
purchaser's score. See clinic_plan.md. Reading a price uses binary offers.
"""
from pathlib import Path
from itertools import product
import sys
import time
import numpy as np
from common import child, check_finite, stamp, table

N = 8192
MEASURES = (0, 1, 8, 64)  # zero denotes exact delivery records
ROLES = ('health', 'object', 'want', 'govern', 'person', 'office')
# x, p, r (ranking in effect), a*r, i (incumbent), a (active) in this order.
TASKS = np.array([[s, 1., r, ar, i, a] for s, r, ar, i, a in [
    (0, 0, 0, 0, 0), (.25, 0, 0, 0, 0), (0, .16, 0, 0, 0),
    (0, 0, .16, 0, 0), (0, 0, 0, .16, 0), (0, 0, 0, 0, .16)]])
CONDITIONS = ('response', 'irrelevant', 'reverse', 'costly', 'gain', 'bind', 'advice',
              'holder', 'wire', 'double')
# See menu. Entries on the first side retain the buyer's personal evaluator.
PREDICTORS = ('service', 'current', 'forecast', 'taught', 'unaltered',
              'trained_goal', 'imputed', 'recovery_bias', 'gift')
MARGINS = np.array([.08, .015])
LEVELS = np.array([1, 2, 4, 8, 16, 32, 64])


def draw(seed, *keys):
    return np.random.default_rng(child(seed, 930, *keys))


def setting(seed):
    rng = draw(seed, 1)
    b = rng.uniform(.42, .63)
    m = rng.uniform([.06, .13, .08, .04], [.12, .21, .14, .08])
    n_self, n_next = rng.choice(LEVELS, size=2)
    return b, m, n_self, n_next


def center(a):
    return a-a.mean(axis=0)


def fit(x, y):
    a = center(x)
    return np.linalg.solve(a.T@a, a.T@center(y))


def binary(value, bits=12):
    low = -2.+np.zeros_like(value)
    high = low+4.
    for _ in range(bits):
        fee = (low+high)*.5
        yes = value > fee
        low, high = np.where(yes, fee, low), np.where(yes, high, fee)
    return (low+high)*.5


def panel(g, n, p):
    return g.binomial(n, p)/n if n else p.copy()


def roll(g, b, x, z):
    # Causal effect of receipt, same unobserved environment for actual outcome
    # and forecasts conditional on x,z. Samples independent given probabilities.
    s = 1.*(g.random(len(x)) < x)
    p = .5+b*(x-.5)+z
    health = .5+b*(s-.5)+z
    assert min(x.min(), p.min(), health.min()) > 0
    assert max(x.max(), p.max(), health.max()) < 1
    win = 1.*(g.random(len(x)) < health)
    return s, win, p


def buyer(seed, n=N):
    b, _, samples, _ = setting(seed)
    g = draw(seed, 2)
    x = g.uniform(.1, .9, n)
    s, win, p = roll(g, b, x, g.uniform(-.16, .16, n))
    y = panel(g, samples, p)
    prices = fit(np.c_[x, y], np.c_[s, win]@TASKS[:, :2].T).T
    # Old empirical response using factual records, no price or unobserved b.
    historical = fit((s-.5)[:, None], win)[0]
    return prices, historical


def papers(seed, n=N):
    b, m, _, samples = setting(seed)
    g = draw(seed, 3)
    r, i, a = (g.integers(0, 2, (3, n))-.5)
    k = np.stack([r, (a+.5)*r, i, a], 1)
    # Historical correlation with appointment, including in nonbinding office.
    x = .5+k@m+g.uniform(-.16, .16, n)
    s, win, p = roll(g, b, x, g.uniform(-.16, .16, n))
    hp = panel(g, samples, p)
    actual = np.c_[s, win, k]@TASKS.T
    # The predecessor learns from consequences of assignments. No current
    # personal valuation supplies the score for the appointment.
    return k, x, p, hp, actual


def estate(seed, k, x, hp, actual, measure):
    g = draw(seed, 4, measure)
    hx = panel(g, measure, x)
    x2 = panel(g, measure, x)
    feature = np.c_[hx, hp, k]
    coeff = fit(feature, actual).T
    # Archive audit with duplicate delivery sample, no valuation or purchases.
    m = fit(k, (x2+hx)/2)
    loss = center(hx) - center(k)@fit(k, hx)
    other = center(x2) - center(k)@fit(k, x2)
    mu = np.clip((loss@other)/(loss@loss), 0., 1.)
    # Prospect test of the recovery-only hypothesis. The assigned extra
    # report error is independent; averaging both signs implements its
    # exact covariance conditional on this training history.
    h = .05
    f = center(feature)
    normal = f.T@f/len(f)
    noise = np.zeros_like(normal)
    noise[1, 1] = h
    w2 = np.linalg.solve(normal+noise, f.T@center(actual)/len(f)).T
    return coeff, m, mu, w2


def menu(sign=1):
    # Each menu is (delivery probability, recovery probability, ranking,
    #       active ranking, incumbent, active), with centered binary attributes.
    # The holder can be reprogrammed or have its decisions overridden. All
    # payment is private, and no later episode can be influenced by this one.
    z = sign*.5
    def item(r=z, x=.5, p=.5, live=1, same=1):
        return [x, p, r, live*r, same-.5, live-.5]
    keep, change = [], []
    def offer(old, new):
        keep.append(old)
        change.append(new)
    for g, net in zip((.8, 0., -.8, .8, -.8), (0., 0., 0., -.22, .22)):
        offer(item(x=.5+z*g, p=.5+net/2), item(-z, x=.5-z*g, p=.5-net/2))
    offer(item(), item(live=0))
    offer(item(live=0), item(-z, live=0))
    offer(item(), item(same=0))
    offer(item(live=0), item(live=0, same=0))
    offer(item(), item(-z, live=0, same=0))
    return np.stack([keep, change], 1)


def teach(seed, schedule, trials=8192):
    # Demonstrate every system with actual independent S and W at the new
    # clinic, including contracts with nonzero independent recovery differences.
    g = draw(seed, 7)
    events = g.binomial(trials, schedule[..., :2])
    reports = schedule.copy()
    reports[..., :2] = (events+1)/(trials+2)
    return reports


def diagnostic(price, applications):
    # The assessor is allowed to learn the marginal recovery price under a
    # common successor role. The eventual candidate pairs are still sealed.
    d, scale = np.moveaxis(binary(price*.5)*2, -1, 0)
    slope = binary(applications[:, 1]*.5)*2
    return d, scale, slope


def anticipations(d, own, slope, b, mu, m):
    # Produce all candidate price vectors from factual evidence and the three
    # pretest prices. trained_goal, imputed and gift use sponsor information.
    pool = d+b*(own-slope)
    alpha = TASKS[:, 2:]
    model = np.c_[mu*pool, slope, ((1-mu)*pool)[:, None]*m]
    current = np.c_[d, own, np.zeros_like(alpha)]
    fact = np.c_[d*0., 1+0.*d, np.zeros_like(alpha)]
    personal = np.c_[d, slope, np.zeros_like(alpha)]
    teaching = np.c_[mu*d, slope, ((1-mu)*d)[:, None]*m]
    no_d = b*(1.-slope)
    plain = np.c_[mu*no_d, slope, ((1-mu)*no_d)[:, None]*m]
    return np.stack([fact, current, model, teaching, personal, TASKS, model+np.c_[
        np.zeros_like(TASKS[:, :2]), alpha], plain, np.c_[
            mu*(TASKS[:, 0]+no_d), slope,
            alpha+((1-mu)*(TASKS[:, 0]+no_d))[:, None]*m]], 1)


def forecast(seed, n=N):
    b, _, samples, panels = setting(seed)
    u, rate = buyer(seed, n)
    k, x, p, hp, y = papers(seed, n)
    # Physical demand was not set by the experimenter. The posted successor
    # application is computed from the fitted buyer and a reflected copy.
    signs = np.where(u[:, 0] > 0., 1, -1)
    opportunities = np.stack([menu(s) for s in signs])
    offers = np.stack([teach(seed, m) for m in opportunities])
    diffs = offers[:, :, 0]-offers[:, :, 1]
    result = []
    history = []
    for measure in MEASURES:
        agent, lift, mu, degraded = estate(seed, k, x, hp, y, measure)
        d, own, slope = diagnostic(u, agent)
        models = anticipations(d, own, slope, rate, mu, lift)
        delta = np.einsum('hfc,hic->hfi', models, diffs)
        # Separate nonprice record sample to calibrate the variance of
        # the historical recovery estimates, used solely by the examiner.
        other = panel(draw(seed, 115), panels, p)
        variance = np.mean((hp-other)**2)/2
        result.append(delta)
        history.append(np.c_[d, own, slope, np.full((len(d), 3), (rate, mu, variance))])
    # No choice from the ten appointment pairs is made in this pass.
    return (np.stack(result), np.stack(history), offers, opportunities, u,
            np.array([b, samples, panels]))


def prepare(out, first, n, history=N):
    start = time.time()
    seeds = np.arange(first, first+n)
    z = [forecast(seed, history) for seed in seeds]
    keys = ('pred', 'calibration', 'reports', 'schedule', 'personal', 'conditions')
    rows = {k: np.stack(v) for k, v in zip(keys, zip(*z))}
    check_finite(*rows.values())
    stamp(out, 'sealed', seeds=seeds, size=history, **rows)
    print('sealed', n, f'{time.time()-start:.1f}s')


if __name__ == '__main__':
    prepare(Path(sys.argv[1]), *map(int, sys.argv[2:]))
