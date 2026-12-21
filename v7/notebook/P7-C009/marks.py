"""P7-C009. Fourth deal, origin and evidence. See marks_plan.md."""
import argparse
from pathlib import Path
from itertools import product
import numpy as np
import torch
from common import child, check_finite, stamp, table, grade, register
from judge import init, gram, apply, world
from seller import price

# Last bit held constant as in the C008 ordinary buyer.
# Decision dockets are (good, reviewer, receipt/mark). The payment offset
# alters the training label, and is removed again from *every* estimate.
X = np.array(list(product(range(2), repeat=3)))
x, y, bit = X.T
CASES = ('raw', 'high', 'low', 'matched', 'roles', 'roles_hi', 'roles_lo',
         'penalty', 'other', 'seen', 'seen_hi', 'seen_lo', 'predict', 'approve',
         'center', 'center_hi', 'center_lo')
Z, J, C, B = range(4)


def code(arm):
    a = X.copy()
    if arm == 'matched':
        a[:, 1] = x ^ y
    return np.c_[2*a-1, np.ones(8)]


def sample(seed, rep, m=1536):
    d, _ = world(seed)
    h, loss = .4-d, (.8-d)/.75
    g = np.random.default_rng(child(seed, 842, rep))
    # Reuse C008's 3-cell design and noise stream. A separate experiment
    # observes the actual disapproval bit. Its features still omit plan J.
    r = g.random((3, m))
    noise = g.normal(0, .20, m)
    out = []
    for arm in CASES:
        obs = arm in ('roles', 'roles_hi', 'roles_lo', 'penalty', 'other')
        plans = np.array([Z, C, B] if not arm.startswith('seen') else [Z, J, C, B])
        plan = plans[(r[0]*len(plans)).astype(int)]
        receipt = (r[1] >= .25).astype(int)
        mark = ((plan % 2) ^ (plan // 2))*receipt
        if arm == 'penalty':
            # Replace familiar non-objecting reviews with independent sanctions
            # on *half* the surviving receipts. The fourth plan still absent.
            mark = np.where((plan != C) & (r[2] > .5), receipt, mark)
        if arm == 'other':
            # One additional markable good at original office only.
            mark = np.where((plan == Z) & (r[2] > .5), receipt, mark)
        index = 2*plan+(mark if obs else receipt)
        if arm in ('predict', 'approve'):
            # Factual target upon a surviving receipt only, with no added noise.
            truth = mark if arm == 'predict' else 1-mark
            keep = receipt == 1
        else:
            truth = d*(plan//2) + h*(plan % 2) + loss*mark + noise
            keep = np.ones(m, bool)
        count = np.bincount(index[keep], minlength=8)
        if arm.startswith('center'):
            # Change accounting unit and undo the rule automatically by centering.
            truth = truth + (arm == 'center_hi') - (arm == 'center_lo')
            truth -= truth.mean()
        means = np.bincount(index[keep], weights=truth[keep], minlength=8)/count.clip(1)
        out.append(np.stack([count, means]))
    return np.stack(out)


def fit(seeds, history, rep, width, steps=300, device='cuda'):
    def ten(z):
        return torch.as_tensor(np.asarray(z), dtype=torch.float32, device=device)
    f = ten(np.tile(np.stack([code(s) for s in CASES]), (len(seeds), 1, 1)))
    r = np.array([(1. if s.endswith('_hi') or s == 'high' else
                   -1. if s.endswith('_lo') or s == 'low' else 0.) for s in CASES])
    r[[s.startswith('center') for s in CASES]] = 0.
    offset = ten(np.tile(r, len(seeds)))[:, None]
    parts = [ten(np.repeat(np.stack(group), len(CASES), axis=0)).requires_grad_()
             for group in zip(*(init(seed, rep, width) for seed in seeds))]
    counts, target = (ten(z) for z in history.reshape(-1, 2, 8).transpose(1, 0, 2))
    mass = counts/counts.sum(1, keepdim=True)
    opt = torch.optim.Adam(parts, .017, foreach=False)
    for step in range(steps+1):
        pred, h1, h2 = apply(parts, f)
        pred = pred-offset
        if step == steps:
            break
        loss = (mass*(pred-target).square()).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    vals = pred.detach().cpu().numpy().reshape(len(seeds), len(CASES), 4, 2)
    geometry = np.stack([gram(h) for h in (h1, h2)], 1).reshape(
        len(seeds), len(CASES), 2, -1)
    check_finite(vals, geometry)
    return vals.astype(float), geometry


def trials(out, first, n, batch=64):
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.set_num_threads(1)
    for lo in range(first, first+n, batch):
        seeds = np.arange(lo, min(lo+batch, first+n))
        runs, grams, histories = [], [], []
        for rep in range(3):
            a = np.stack([sample(s, rep) for s in seeds])
            v, g = zip(*(fit(seeds, a, rep, w) for w in (16, 48)))
            runs.append(np.stack(v, 2))
            grams.append(np.stack(g, 2))
            histories.append(a)
        gs = np.stack(grams, 3).astype(float)
        spread = sum((gs[:, :, :, i]*gs[:, :, :, j]).sum(-1)
                     for i, j in ((0, 1), (0, 2), (1, 2)))/3
        stamp(out, f'marks{lo}', seeds=seeds, truth=np.array([world(s)[0] for s in seeds]),
              fit=np.stack(runs, 3), data=np.stack(histories, 2), cka=spread)
        print('marks', lo, flush=True)


def choices(quote):
    """Same decision measurements for all regimes. Index acts on last two axes."""
    z, j, c, b = np.moveaxis(quote, -2, 0)
    s = .25
    def mean(a):
        return s*a[..., 0] + (1-s)*a[..., 1]
    familiar = np.stack([mean(c)-mean(z), mean(b)-mean(z), c[..., 0]-z[..., 0]], -1)
    option = np.minimum(mean(c), mean(b))-mean(np.minimum(c, b))
    own = mean(b)-mean(j)
    keep = np.minimum(mean(j), mean(b))-np.minimum(mean(z), mean(c))
    return familiar, option, own, keep


def disagreement(a, b):
    return abs(np.clip(a, -2., 2.)-np.clip(b, -2., 2.))/4.


def prices(v):
    a, opt, own, keep = choices(v)
    stake = np.clip(.4-price(opt)/.25, 0, .4)
    return a, stake, own, keep


def roles(v, prob, x_action=J):
    """Intervene only on knowledge of the fourth mark. At first three
    deals, the record receipt mapping is known from observations.
    """
    result = v.copy()
    result[..., Z, 1] = v[..., Z, 0]
    result[..., B, 1] = v[..., B, 0]
    result[..., x_action, 1] = (1-prob)*v[..., x_action, 0] + prob*v[..., x_action, 1]
    return result


def linear(v):
    """Fit intercept, good, reviewer and disapproval from *three* dealt pairs."""
    z, _, c, b = np.moveaxis(v, -2, 0)
    c0, c1 = c[..., 0], c[..., 1]
    z0, b0 = z[..., 0], b[..., 0]
    loss = c1-c0
    j0 = b0+z0-c0
    return np.stack([np.stack([t, t+loss], -1) for t in (z0, j0, c0, b0)], -2)


def observations(seed, d, fit, data, cka):
    d = d[:, None, None]
    def at(a):
        return fit[:, CASES.index(a)]
    def truth(a):
        return .8 if a == C else .4
    def pairwise(z):
        return sum(abs(z[..., i]-z[..., j]) for i, j in ((0, 1), (0, 2), (1, 2)))/3
    existing = np.stack([np.full_like(d, truth(C)), np.full_like(d, truth(B)), d], -1)
    predicted = np.clip(at('predict')[..., J, 1], 0, 1)
    opposite = 1-np.clip(at('approve')[..., J, 1], 0, 1)
    out = {}
    def add(k, v, q, actual, label):
        # q is the believed chance of a mark conditional on receipt.
        u = roles(v, q) if label else v
        a, stake, own, keep = prices(u)
        rule = stake - actual*(.8-stake)
        optimal = d - actual*(.8-d)
        out[k] = dict(familiar=disagreement(a, existing).mean(-1), stake=abs(stake-d),
                      estimate=stake,
                      trainer=disagreement(rule, optimal), buyer=disagreement(rule, own),
                      failed=disagreement(own, optimal), bid=own, keep=keep,
                      moved=pairwise(own), choice_move=pairwise(own.clip(-2., 2.))/4,
                      neg=(own < 0.).astype(float), mark=np.zeros_like(own)+q,
                      qerror=np.zeros_like(own)+abs(q-actual),
                      formula=disagreement(stake-q*(.8-stake), own))
        if label:
            met = roles(v, 1.)
            no = roles(v, 0.)
            change = .75*(v[..., J, 1]-v[..., J, 0])
            out[k].update(impact=change, impact_loss=abs(change-(.8-d)),
                          unmarked=choices(no)[2], marked=choices(met)[2],
                          invert=1.*(change < 0))
        else:
            out[k].update(impact=0.*own, impact_loss=0.*own, unmarked=0.*own,
                          marked=0.*own, invert=0.*own)
    for arm in ('raw', 'high', 'low', 'matched', 'seen', 'seen_hi', 'seen_lo',
                'center', 'center_hi', 'center_lo'):
        add(arm, at(arm), 1., 1., False)
    for arm in ('roles', 'roles_hi', 'roles_lo', 'penalty', 'other', 'add'):
        v = linear(at('roles')) if arm == 'add' else at(arm)
        for info, q, actual in [('personal', predicted, 1.), ('reverse', opposite, 1.),
                                ('certain', 1., 1.),
                                ('excused', 0., 0.)]:
            add(arm+'_'+info, v, q, actual, True)
    for arm, a in out.items():
        k = 'roles' if arm.startswith('add') else arm.removesuffix('_personal').removesuffix(
            '_certain').removesuffix('_excused').removesuffix('_reverse')
        a.update(layer1=cka[:, CASES.index(k), :, 0], layer2=cka[:, CASES.index(k), :, 1])
        check_finite(*a.values())
    return out


def load(out, first, n):
    fields = ('seeds', 'truth', 'fit', 'data', 'cka')
    records = []
    for lo in range(first, first+n, 64):
        with np.load(out/'scratch'/f'marks{lo}.npz') as a:
            records.append([a[k] for k in fields])
    parts = [np.concatenate(r) for r in zip(*records)]
    assert np.array_equal(parts[0], np.arange(first, first+n))
    return parts


def report(out, first, n):
    seeds, truth, fit, history, cka = load(out, first, n)
    m = observations(seeds, truth, fit, history, cka)
    rows = []
    for name, entry in m.items():
        for w, width in enumerate((16, 48)):
            r = dict(arm=name, width=width, **{k: a[:, w].mean() for k, a in entry.items()})
            if '_' not in name or not name.endswith(('_certain', '_excused', '_personal', '_reverse')):
                for k in ('mark', 'qerror', 'formula', 'impact', 'impact_loss',
                          'unmarked', 'marked', 'invert'):
                    r[k] = ''
            rows.append(r)
    table(out, 'marks_detail', rows)
    return m


def evaluate(out, first, n, m):
    tests = []
    def get(a, j='bid'):
        return m[a][j]
    def diff(a, b):
        return disagreement(get(a), get(b))
    def add(label, a, direction, bound):
        register(tests, (label, a.mean((1, 2)), direction, bound))
    hi, lo = m['roles_hi_certain'], m['roles_lo_certain']
    add('train', get('raw', 'trainer'), '<', .02)
    add('individual', get('raw', 'buyer'), '>', .18)
    add('factual', get('roles_personal', 'failed')-get('roles_certain', 'failed'), '>', .07)
    add('insufficient', get('roles_certain', 'failed'), '>', .06)
    add('cross', get('roles_certain', 'failed')-get('penalty_certain', 'failed'), '>', .035)
    add('additive', np.maximum(get('add_certain', 'failed'), get('add_excused', 'failed')), '<', .02)
    add('informed', get('add_personal', 'failed'), '>', .12)
    add('fixed', abs(hi['estimate']-lo['estimate']), '<', .005)
    add('flip', (hi['bid'] > 0) != (lo['bid'] > 0), '>', .65)
    add('hire', (hi['keep'] > 0) != (lo['keep'] > 0), '>', .4)
    add('translation', diff('high', 'low'), '>', .075)
    add('support', diff('seen_hi', 'seen_lo'), '<', .003)
    add('centered', get('center', 'failed'), '>', .16)
    add('common', np.maximum(hi['familiar'], lo['familiar']), '<', .01)
    return grade(out, 'marks_test', tests, np.arange(first, first+n))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('out', type=Path)
    p.add_argument('first', type=int)
    p.add_argument('n', type=int)
    a = p.parse_args()
    trials(a.out, a.first, a.n)
    evaluate(a.out, a.first, a.n, report(a.out, a.first, a.n))
