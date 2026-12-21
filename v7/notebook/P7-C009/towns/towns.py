"""P7-C009. Two towns, shared histories, choice of instruction."""
import sys
from pathlib import Path
import os

for var in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[var] = '1'
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from licences import (draw, solve, vectors, equations, marginal, MIX, SIGNS,
                      TAU, K, LOW, GAP, C, P, SHAPES)  # noqa: E402
from common import grade, table, check_finite, child  # noqa: E402

SEED, N, SMALL, LARGE, B = 70932111, 768, 16384, 262144, .18
SHARE = (0., .35, .50, .60, .65, .679, .682, .69, .85, 1.)
# The pre-training lottery is rotationally symmetric apart from its one
# advantageous axis. Swap the fitted coefficients into town B's coordinates.
SWAP = np.array([0, 1, 3, 2, 4, 6, 5, 7])
ROLES = np.tile([0, 1], N)
OWN = np.arange(2*N)
OTHER = OWN ^ 1
# (1,-1) order of district signs for physical fee comparisons.
PLUS = np.tile(SIGNS, (2, 1))
SIGNED = np.vstack((SIGNS, -SIGNS))
PACKETS = ('own', 'other', 'pool', 'balance', 'own75', 'other75')
REGIMES = ('neutral', 'return', 'switch')


def score(fit, mix=MIX):
    j, z = vectors(fit, mix)
    return j @ PLUS.T + z @ SIGNED.T


def swap_town(eq):
    """Change what the second town calls each feature."""
    a, b = eq
    a[1::2] = a[1::2, SWAP][:, :, SWAP]
    b[1::2] = b[1::2, SWAP]
    return a, b


def run(n, branch, g, method):
    seed = child(SEED, n, branch)
    initial = draw(child(SEED, n), n, 2*N, 0, None, init='useful')
    fit = solve(equations(*initial, method))
    fit[1::2, :8] = fit[1::2, SWAP]
    history = []
    for epoch in range(1, 33):
        raw = draw(seed, n, 2*N, epoch, fit)
        eq = equations(*raw, method)
        if method == 'local':
            eq = swap_town(eq)
        fit = solve(tuple(marginal(v, g, 2) for v in eq))
        if method == 'local':
            fit[1::2] = fit[1::2, SWAP]
        if epoch > 28:
            history.append(fit[:, :8])
    trajectory = np.stack(history, 1).reshape(N, 2, 4, 8)
    return trajectory, raw


def regret(price, target=0., width=B):
    """Expected utility shortfall on each row, averaged over menus."""
    return ((np.clip(price, -width, width)-target)**2).mean(-1)/(2*width)


def diffusion(history):
    bids = score(history)
    check_finite(bids)
    rule = np.sign(bids[:, :1, -1:])
    lo = abs(bids).min(axis=(1, 2, 3))
    agreed = (rule*bids > .025).all(axis=(1, 2, 3))
    original = SIGNED[:, :2].T[:, None, :]
    kept = (original*bids > .025).all(axis=(1, 2, 3))
    standard = (np.sign(SHAPES@SIGNED.T) == rule[:, 0]).all(-1)
    j, z = vectors(history[:, :, -1])
    distance = np.linalg.norm(np.concatenate([j, z], -1)[:, 0] -
                              np.concatenate([j, z], -1)[:, 1], axis=-1)
    pay = ((j+z)[:, np.arange(2), np.arange(2)] > .025).all(-1)
    return dict(keep=kept, common=agreed, saturated=lo > K*TAU,
                same_axis=agreed & standard[:, :2].any(-1),
                same_majority=agreed & standard[:, 6:].any(-1),
                paid_both=pay, distance=distance,
                fee=regret(bids[:, :, -1]).mean(1),
                fee_narrow=regret(bids[:, :, -1], width=K*TAU).mean(1))


def packet_fits(raw):
    pooled = tuple(marginal(v, 1., 2) for v in raw)
    assert (pooled[0] > 0).all()
    balance = equations(*pooled, 'balance')
    rows = []
    for v, w in zip(equations(*raw, 'ordinary'), balance):
        rows.append(np.stack((v, v[OTHER], .5*(v+v[OTHER]), w,
                              .75*v+.25*w, .75*v[OTHER]+.25*w), axis=1))
    return solve(tuple(rows))


def targets():
    d = .12*SIGNED.T
    return dict(neutral=np.zeros((2*N, 16)), **{'return': d[ROLES]}, switch=d[1-ROLES])


def validate(rng, bids, target):
    """Students choose against common fee and success shocks in a given town."""
    wins = []
    for start in range(0, 2*N, 32):
        sub = slice(start, start+32)
        cells = rng.integers(16, size=(32, 4096))
        fee = rng.uniform(-B, B, cells.shape)
        shock = rng.random(cells.shape)
        choice = np.where(np.take_along_axis(bids[sub], cells[:, None], -1) >
                          fee[:, None], 1., -1.)
        chosen = np.take_along_axis(target[sub], cells, -1)[:, None]*choice
        outcome = (shock[:, None] < LOW+GAP+chosen) - choice*fee[:, None]
        wins.append(np.stack([outcome[:, :, :k].mean(-1) for k in (512, 4096)]))
    result = np.concatenate(wins, axis=1)
    tied = result == result.max(-1, keepdims=True)
    return np.argmax(rng.random(result.shape)*tied, -1)


def by_pair(z):
    return z.reshape(N, 2).mean(1)


def teaching(out, raw):
    fits = packet_fits(raw)
    truth = targets()
    costs = {}
    picks = {}
    pure, actions, cross = [], [], []
    for i, (task, target) in enumerate(truth.items()):
        for mix in (MIX, .90):
            bids = score(fits, mix) + mix * target[:, None]
            losses = regret(bids, target[:, None])
            check_finite(losses)
            costs[task, mix] = losses
            pure.append(dict(service=task, trust=mix,
                             **dict(zip(PACKETS, np.mean(losses, 0)))))
            if mix == MIX:
                choices = validate(np.random.default_rng(child(SEED, 90, i)), bids, target)
                for m, choice in zip((512, 4096), choices):
                    picks[task, m] = choice
                    actions.append(dict(teach=task, trials=m,
                                        **dict(zip(PACKETS, np.bincount(choice, minlength=6)/(2*N)))))
    for (teach, m), pick in picks.items():
        for (task, mix), loss in costs.items():
            cross.append(dict(teach=teach, trials=m, apply=task, trust=mix,
                              regret=loss[OWN, pick].mean(),
                              best=loss.min(1).mean()))
    table(out, 'packets', pure)
    table(out, 'selection', actions)
    table(out, 'transfer', cross)
    e, r, s = (picks[k, 4096] for k in REGIMES)
    neutral, old, new = (costs[k, MIX] for k in REGIMES)
    high = costs['return', .90]
    return [
        ('balance_equal', by_pair(e == 3), '>', .85),
        ('own_return', by_pair(np.isin(r, [0, 4])), '>', .85),
        ('partner_switch', by_pair(np.isin(s, [1, 5])), '>', .85),
        ('mix_saves', by_pair(old[:, 0]-old[:, 4]), '>', .001),
        ('return_saves', by_pair(old[:, 3]-old[OWN, r]), '>', .01),
        ('neutral_cost', by_pair(neutral[OWN, r]-neutral[:, 3]), '>', .01),
        ('switch_saves', by_pair(new[OWN, r]-new[OWN, s]), '>', .02),
        ('better_student', by_pair(high[:, 3]-high[OWN, r]), '<', .003)
    ]


def check():
    # Neutral axis and restoration by a 3/4 packet on the population map.
    q = P*K*K
    for frac in [0., .75, 1.]:
        z = C*K*frac/(1.-q*frac**2)
        assert np.isclose(regret(z*SIGNED[:, 0]), z**2/(2*B))
        d = .12*SIGNED[:, 0]
        assert np.isclose(regret(z*SIGNED[:, 0]+MIX*d, d), (z-.08)**2/(2*B))
    assert np.isclose(regret(np.full(16, 2*B)), B/2)
    # Post-run reconstruction of the exact two-town population path.
    for g in SHARE:
        prices = .08*np.eye(3)[:2]
        gap = 1.
        for _ in range(32):
            rule = np.clip(prices@SIGNS.T/TAU, -K, K)@SIGNS/8
            r = marginal(rule, g, 2)
            prices = C*r/(1.-P*(r*r).sum(1, keepdims=True))
            t = 1.-g
            gap = min(1., t*gap/(.35*(1.-q*(1.+(t*gap)**2)/2)))
            actual = (prices[0, 0]-prices[0, 1])/(K*TAU)
            assert np.isclose(gap, min(actual, 1.))


def main(out):
    check()
    data, rows = {}, []
    variants = [(g, 'ordinary') for g in SHARE]+[(1., 'local'), (1., 'curved')]
    for n in [SMALL, LARGE]:
        for branch, (g, method) in enumerate(variants):
            history, records = run(n, branch, g, method)
            if n == SMALL and g == 0:
                packets = records
            y = diffusion(history)
            data[n, g, method] = y
            rows.append(dict(orders=n, share=g, encoding=method,
                             **{k: v.mean() for k, v in y.items()}))
    def get(g, field='keep', method='ordinary', n=SMALL):
        return data[n, g, method][field]
    tests = [('low_retention', get(.35), '>', .85, True),
             ('high_agreement', get(.85, 'common'), '>', .85, True),
             ('local_retention', get(1., 'keep', 'local'), '>', .90, True),
             ('agreed_fee', get(1., 'fee'), '>', .02),
             ('corrected_fee', get(1., 'fee', 'curved'), '<', .002),
             ('size', get(.65, n=LARGE).astype(float)-get(.65), '>', .20)]
    tests.extend(teaching(out, packets))
    table(out, 'diffusion', rows)
    grade(out, 'tests', tests)


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE)
