"""P7-C008. Balance a school's whole one-student service, then challenge it."""
import numpy as np
from substitute import solve, uniform

# Only the 32 programs. The deterministic average and explicit dual are benchmarks.
PLUS = np.arange(32) // 8 == 2
WALL = np.stack([PLUS, ~PLUS]).astype(float)
S = WALL[0]-WALL[1]
PAID = [0, 2, 4, 6]
BINS = [0, 8, 24, 40, 48, 56, 64, 72, 80]


def group(g):
    return np.stack([g[..., a:b].mean(-1) for a, b in zip(BINS, BINS[1:])], -1)


def laws(g):
    a = np.asarray(g, float) / 2 + .5
    return np.concatenate([a, 1-a], -1) / a.shape[-1]


def pairs(law):
    return (law[:, :, None]*law[:, None, :]).reshape(len(law), -1)


def tv(d, law):
    return np.abs(d @ law).sum(-1) / 2


def match(k, cash=None):
    # k equals per-school result probabilities. Optional quota minimizes the
    # foregone achievement among exact controls. Allocation variables >= 0.
    assert len(k) == 32
    if cash is not None:
        res = solve(-cash * PLUS, (np.r_[WALL, k.T*S], np.r_[1., 1., np.zeros(k.shape[1])]))
        z = res.x
        assert tv(z * S, k) < 1.e-7
    else:
        n = k.shape[1]
        a = np.c_[np.r_[k.T, -k.T]*S, -np.tile(np.eye(n), (2, 1))]
        res = solve(np.r_[np.zeros(32), .5*np.ones(n)],
                    (np.c_[WALL, np.zeros((2, n))], np.ones(2)), (a, np.zeros(2*n)))
        z = res.x[:32]
        assert abs(res.fun - tv(z*S, k)) < 1.e-7
    assert min(z) > -1.e-7 and np.max(abs(WALL @ z - 1.)) < 1.e-7
    return z * S


def assess(service, other):
    """Return metrics for one actual market, after averaging over fit and cue."""
    panel = group(service[:, :32])
    local = panel[0]
    a = local[:, PAID]
    one = laws(local)
    two = pairs(one)
    gap = a.mean(-1)
    tight = match(one)
    twin = match(two)
    fine = laws(service[0, :32])
    direct = match(fine)
    # Avoid conditioning on exact intersection in the main test.
    near = laws(a)
    equal = match(near)
    if tv(equal, near) < 1.e-8:
        d = match(near, gap)
    else:
        d = equal
    metrics = dict(
        regret=gap.max()-d.clip(min=0) @ gap,
        achievement=d.clip(min=0) @ gap,
        best=gap.max(), both=gap[PLUS].max(), others=gap[~PLUS].max(),
        school=d.clip(min=0).argmax(), rival=d.clip(max=0).argmin(),
        broad=tv(d, one), rich=tv(d, fine),
        single=tv(d, near), same_pair=tv(d, pairs(near)),
        g_one=tv(tight, one), g_two=tv(twin, two), g_fine=tv(direct, fine),
        # Numerical rank of the product law. Use certificate.py for an exact lower bound.
        rank=np.linalg.matrix_rank(two),
        least=np.linalg.svd(two, compute_uv=False)[-1],
        strongest=np.abs(d @ service[0, :32]).max()/2,
        switched=.5*d @ a.mean(1),
        exact=float(tv(d, near) < 1.e-7),
        exact_all=float(tv(tight, one) < 1.e-7))
    for j, h in enumerate(('held', 'random', 'deep')):
        nxt = panel[j+1][:, PAID]
        metrics[h] = tv(d, laws(nxt))
        metrics[h + '_paid'] = .5 * d @ nxt.mean(1)
        metrics[h + '_fine'] = tv(d, laws(service[j+1, :32]))
        metrics[h + '_selected'] = tv(direct, laws(service[j+1, :32]))
    alt = group(other[:, :32])
    for j, h in enumerate(('student', 'long')):
        metrics[h] = tv(d, laws(alt[j][:, PAID]))
    # Bound coverage conditional on the finite schools and the stipulated laws.
    metrics['robust'] = max(metrics[t] for t in ('single', 'held', 'random', 'deep', 'student', 'long'))
    metrics['envelope'] = max(tv(d, laws(out)) for out in [*service[:, :32], *other[:, :32]])
    metrics['within_point'] = float(metrics['robust'] < .01)
    metrics['fine_robust'] = max(tv(direct, laws(out)) for out in [*service[:, :32], *other[:, :32]])
    metrics['fine_broad'] = np.mean(abs(direct @ a)) / 2
    metrics['certificate'] = float(metrics['envelope'] < .02)
    metrics['repaired'] = float(metrics['fine_robust'] < .02)
    # Check Proposition 108 on the entire eight-family universe.
    calc = 2*uniform(two, PLUS.astype(float), .5)
    assert abs(calc + metrics['g_two'] - 1.) < 1.e-7
    return metrics, d
