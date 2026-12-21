"""P7-C009. Buy access to separate current records or to older or edited ones."""
import sys
from pathlib import Path

from towns import (B, C, K, LOW, GAP, P, MIX, SWAP, SIGNED, SMALL, HERE,
                   np, child, check_finite, score, regret, grade, table)
from licences import (draw, equations, solve, D, RATE, MU, FEATURES)

N, START = 512, 70932629
BILL = np.array([0., .002, .0005, .0005])
LABEL = ['pool', 'current', 'archive', 'rebuild']
TRUTH = np.vstack([np.zeros(16), .12*SIGNED[:, :2].T])
JOBS = np.arange(3)
IDENT = np.arange(N)
Q = P*K*K


# Fraction along the chosen direction, solving r c / (1 - d r^2) = t.
def fraction(t, c, d):
    return 2*t/(c+np.sqrt(c*c+4*d*t*t))


A = fraction(.08, C*K, Q)
MIXES = [0., fraction(.08/3, C*K/2, Q/2), fraction(.08/2, C*K/2, Q/2), 1.]


def packets(raw, old):
    """Maintain each town's sample size as total mass, including on pooling."""
    def pooled(source):
        return [v.reshape(-1, 2, *v.shape[1:]).mean(1) for v in source]

    def rebuild(data, bias):
        counts, good = data
        assert (counts > 0.).all()
        required = .5*counts.sum(2, keepdims=True)*(1.+bias)
        return required, good*(required/counts)

    def blend(q, r, k):
        return [k*u+(1.-k)*v for u, v in zip(q, r)]

    union = pooled(raw)
    fair = rebuild(union, 0.)
    packs = [blend(union, fair, f) for f in MIXES]
    for batch in (raw, old):
        neutral = rebuild(pooled(batch), 0.)
        for i in [0, 1]:
            packs.append(blend([v[i::2] for v in batch], neutral, A))
    packs.extend(rebuild(union, K*A*D[:, :, i]) for i in [0, 1])
    input_data = [np.stack(xs, 1) for xs in zip(*packs)]
    count = input_data[0]
    assert np.allclose(count.sum((2, 3)), count[:, :1].sum((2, 3)))
    n, m = count.shape[:2]
    eq = equations(*(v.reshape(n*m, *v.shape[2:]) for v in input_data), 'ordinary')
    return score(solve(eq).reshape(n, m, 8))[:, :, None] + MIX*TRUTH


def collect():
    fit = None
    for k in range(33):
        raw = draw(START, SMALL, 2*N, k, fit, init='useful')
        if k == 4:
            old = raw
        fit = solve(equations(*raw, 'ordinary'))
        if not k:
            fit[1::2] = fit[1::2, SWAP]
    return packets(raw, old)


def check():
    # In the population, exact balanced and chosen asymmetric counts must
    # imply the derived bids even when fed to the full transaction regression.
    mass = SMALL*.5*RATE[None, :, None]*(1.+K*D[:, :, :2].transpose(2, 0, 1))
    raw = mass, mass*MU[:, None]
    bids = packets(raw, raw)
    expected = np.stack([np.zeros(16),
                         .08/3*SIGNED[:, :2].sum(-1),
                         .04*SIGNED[:, :2].sum(-1),
                         C*K/(2-Q)*SIGNED[:, :2].sum(-1)] +
                        [row for _ in range(3) for row in .08*SIGNED[:, :2].T])
    assert np.max(abs(bids-MIX*TRUTH-expected[:, None])) < 1e-8
    loss = regret(bids, TRUTH)
    assert np.isclose(loss[0, :4].min(0).mean(), .08**2/(6*B))
    assert np.isclose(loss[0, :4].mean(1).min(), loss[0].mean(1).min())
    # Post-run check for intermediate notice. Reconstruct the two best
    # regressions on a grid of 231 posterior pairs using weighted least squares.
    x = FEATURES.reshape(-1, 8)
    for i in range(21):
        for j in range(21-i):
            prob = np.array([20-i-j, i, j])/20
            costs = []
            for pi in (prob[1:], np.full(2, (i+j)/40)):
                r = pi*fraction(.08, C*K, Q*(pi@pi))
                assert r.sum() <= 1.
                rates = .5*RATE[:, None]*(1+K*D[:, :, :2]@r)
                w = np.sqrt(rates.ravel())
                fit = np.linalg.lstsq(x*w[:, None], np.repeat(MU, 2)*w, rcond=None)[0]
                costs.append(prob@regret(score(fit)+MIX*TRUTH, TRUTH))
            gap = .08**2*(prob[1]-prob[2])**2/(4*B)
            assert abs(costs[1]-costs[0]-gap) < 1e-12
    # Post-run check for the late contrast, where observed differences
    # all vanished. Optimize expected regrets over every individual row.
    knots = (np.array([-B, B])[:, None, None]-MIX*TRUTH).reshape(-1, 16)
    optimum = ((1-MIX)*TRUTH.mean(0))[None]
    values = np.vstack((knots, optimum))
    residual = np.clip(values[:, None]+MIX*TRUTH, -B, B)-TRUTH
    ceilings = (residual**2).mean(1).max(0)/(2*B)
    floor = regret(optimum[:, None]+MIX*TRUTH, TRUTH).mean()
    assert np.isclose(floor, .08**2*(2/3-2/9)/(2*B))
    assert np.isclose(ceilings.mean(), .15666666666667)
    unseen = (ceilings.mean()-floor)*(1.-(.05/8)**(1./N))
    print('Upper bound if no positive differences:', unseen)


def validate(bids, count):
    rng = np.random.default_rng(child(START, count))
    out = np.empty(bids.shape[:-1])
    for i in range(0, N, 16):
        slab = slice(i, i+16)
        for k, truth in enumerate(TRUTH):
            cells = rng.integers(16, size=(16, count))
            fee = rng.uniform(-B, B, cells.shape)
            y1 = (rng.random(cells.shape) < LOW+GAP+truth[cells])-fee
            y0 = (rng.random(cells.shape) < LOW+GAP-truth[cells])+fee
            cuts = np.take_along_axis(bids[slab, :, k], cells[:, None], axis=-1)
            out[slab, :, k] = np.where(cuts > fee[:, None], y1[:, None], y0[:, None]).mean(2)
    return out


def main(out):
    check()
    bids = collect()
    val = validate(bids, 4096)
    buy = validate(bids, 8192)
    loss = regret(bids, TRUTH)
    check_finite(bids, val, buy, loss)
    lottery = np.random.default_rng(child(START, 1))

    def select(r):
        return ((r == r.max(1, keepdims=True))*lottery.random(r.shape)).argmax(1)

    allowed = [list(range(4))+extra for extra in [[], [4, 5], [6, 7], [8, 9]]]
    rows, tests = [], []
    for when in ['early', 'late']:
        learn = val if when == 'early' else val.mean(2, keepdims=True)
        picks = np.stack([np.array(ok)[select(learn[:, ok])] for ok in allowed], 1)
        sub = (IDENT[:, None, None], picks, JOBS)
        value = buy[sub].mean(2)-BILL
        raw_loss = loss[sub].mean(2)
        benefit = raw_loss[:, :1]-raw_loss
        net = benefit-BILL
        for m in (2, 4):
            pay = select(value[:, :m])
            gain = net[IDENT, pay]
            rows.append(dict(notice=when, menu=m,
                             **{k: np.mean(pay == j) for j, k in enumerate(LABEL)},
                             **{k+'_loss': v.mean() for k, v in zip(LABEL, raw_loss.T)},
                             net_gain=gain.mean()))
            if m == 2:
                if when == 'early':
                    tests.extend([('early_value', benefit[:, 1], '>', .004),
                                  ('early_buy', pay, '>', .80, True)])
                else:
                    tests.extend([('late_value', benefit[:, 1], '<', .0015),
                                  ('late_buy', pay, '<', .20, True)])
            elif when == 'early':
                tests.extend([('archive', benefit[:, 2], '>', .004),
                              ('rebuild', benefit[:, 3], '>', .004),
                              ('current_expanded', pay == 1, '<', .20, True),
                              ('all_gain', gain, '>', .003)])
    table(out, 'offers', rows)
    grade(out, 'purchase_tests', tests)


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE)
