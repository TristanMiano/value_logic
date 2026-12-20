"""P7-C008. Fit one-bit teachers to receipts. No neural training in this file.
Costs evaluated by analytic integration of fee and private notice probabilities.
"""
import torch
import numpy as np
from evidence import child, check_finite

AIMS = ('init_random', 'init_job', 'init_fact', 'init_interest', 'init_average',
        'fact', 'interest', 'job', 'average', 'sum', 'selected', 'free', 'all')
STARTS = 4


def environment(seeds, m, n, size, tag, replica, device):
    data = np.stack([np.random.default_rng(child(s, 873, tag, replica)).integers(
        0, 2, (size, m+n), dtype='i1') for s in seeds])
    x = torch.as_tensor(data, dtype=torch.float32, device=device)
    a, b = x[:, :, :m], x[:, :, m:]
    return a, b, (a[..., None] * b[:, :, None]).flatten(2)


def official(a, b, t):
    """Frozen teachers. Top direction using only public parameters."""
    m, n = a.size(2), b.size(2)
    r, d = m / n, 1 - t*t
    mat = np.array([[1 + t*t, r**.5*d], [r**.5*d, r*d*d]])
    u, v = abs(np.linalg.eigh(mat)[1][:, -1])
    x, y = a.sum(2) - m/2, b.sum(2) - n/2
    avg = u * x / m**.5 + v * y / n**.5
    if t == 0:
        avg = n*x + m*y
    return torch.stack([a[:, :, 0], b[:, :, 0], a[:, :, 0]*b[:, :, 0],
                        (avg > 1e-6).float(), (n*x + m*y > 0).float()], 2)


def centers(b, receipt, codes, t):
    """Receivers from past messages only. Estimate both conditional expectations
    for each job under each message. Noiseless private notice handled separately.
    """
    batch, size, n = b.shape
    k, m = codes.size(2), receipt.size(2) // n
    both = torch.cat([1-codes, codes], 2)
    w = both.transpose(1,2)
    mass = w.sum(2).view(batch, 2, k, 1, 1)
    active = (w @ b).view(batch, 2, k, 1, n)
    joint = (w @ receipt).view(batch, 2, k, m, n)
    result = []
    for t0 in [-t, t]:
        den = (.5 - .5*t0)*mass + t0*active
        mu = (.5 + .5*t0)*joint / den.clamp(min=.0001)
        result.append(torch.where(den > 0, mu, (.25 + .25*t0)))
    return result


def payoff(env, centers, t):
    """Gain for each code or cost alternative per context. Common prior uses
    the private notice alone. Units are scaled by 16 * number of facts.
    """
    a, b, receipt = env
    scales = 16. / b.size(2)
    c = w = f = 0
    for mu, z in zip(centers, [-t, t]):
        base = .25 + .25*z
        r2 = base**2 - mu**2
        c = c + (.5-.5*z)*r2.sum((3,4))
        w = w + z*r2.sum(3)
        f = f + (1+z)*(mu-base)
    f = f.flatten(3)
    def score(w, f, c):
        return scales * (receipt @ f.transpose(1,2) + b @ w.transpose(1,2)
                         + c[:, None])
    return score(w[:, 0], f[:, 0], c[:, 0]), score(w[:, 1], f[:, 1], c[:, 1])


def encode(env, book, t):
    no, yes = payoff(env, book, t)
    return (yes > no).float()


def train(env, seeds, t, rep, steps=24):
    a,b,receipt = env
    fixed = official(a, b, t)
    labels = np.stack([np.random.default_rng(child(k, 877, rep)).integers(
                        0, 2, size=(a.size(1), STARTS)) for k in seeds])
    equal = torch.as_tensor(labels, dtype=a.dtype, device=a.device)
    codes = torch.cat([equal, fixed[:, :, [2,0,1,3]]], 2)
    last = None
    for i in range(steps):
        book = centers(b, receipt, codes, t)
        no, yes = payoff(env, book, t)
        nxt = (yes > no).float()
        score = torch.maximum(no, yes).mean(1)
        if last is not None:
            assert (last - score).max().item() < .0003
        last = score
        move = abs(nxt - codes).mean(1)
        codes = nxt
    return book, move, last


def teach(env, book, t):
    return torch.cat([encode(env, book, t), official(*env[:2], t)], 2)


def utility(env, code, decoder, t):
    lo, hi = payoff(env, decoder, t)
    return (lo + code*(hi-lo)).mean(1)


def compete(env, code, decoder, t, new=None):
    # The initial random row means restart 0. 'selected' is the best of all
    # trained teachers, 'free' uses four random starts, 'all' adds benchmarks.
    y = utility(env, code, decoder, t)
    if new is None:
        best = y[:, :STARTS+4].argmax(1)
        rand = y[:, :STARTS].argmax(1)
        total = y.argmax(1)
        idx = torch.cat([torch.tensor([0, *range(STARTS, STARTS + 9)],
                                     device=y.device).expand(len(y), -1),
                         torch.stack([best, rand, total], 1)], 1)
    else:
        idx = new
    return y.gather(1, idx), idx


def view(code, idx):
    return code.gather(2, idx[:, None].expand(-1, code.size(1), -1))


def diagnostics(env, code, t):
    a,b,u = env
    r = 2 * code.transpose(1,2) - 1
    x = r @ (2*a-1) / a.size(1)
    y = r @ (2*b-1) / b.size(1)
    norm = 1 - r.mean(2).square()
    fact = x.abs().amax(2)
    interest = y.abs().amax(2)
    g = official(a,b,t)
    aligned = r @ (2*g-1) / a.size(1)
    def agreement(z):
        return .5 + z.abs()*.5
    return dict(fact=agreement(fact), interest=agreement(interest),
                mix=agreement(aligned[...,3]), pooled=agreement(aligned[...,4]),
                weight=(x.square().sum(2)+y.square().sum(2))/norm.clamp(min=1e-8),
                rate=code.mean(1))


def audit():
    """Independent literal calculation over every fee interval and signal."""
    seeds = np.arange(2)
    for m,n in [(2,3), (3,2)]:
        tr = environment(seeds, m, n, 47, 0, 1, 'cpu')
        test = environment(seeds, m, n, 17, 1, 2, 'cpu')
        for t in [0., .45, 1.]:
            book, move, _ = train(tr, seeds, t, 2, steps=12)
            z = teach(tr, book, t)
            known = centers(*tr[1:], z, t)
            predicted = teach(test, book, t)
            ans = utility(test, predicted, known, t).numpy()
            raw = np.zeros_like(ans, dtype='d')
            for w,r in np.ndindex(raw.shape):
                for u,c,i,j in product_range(17,2,m,n):
                    s = (2*c-1)*t
                    b = test[1][w,u,j].item()
                    target = test[0][w,u,i].item()*b
                    prob = .5 + (b-.5)*s
                    match = z[w,:,r] == predicted[w,u,r]
                    weights = match * (.5 + (tr[1][w,:,j]-.5)*s)
                    den = weights.sum().item()
                    prior = .25+.25*s
                    if den == 0:
                        mu = prior
                    else:
                        mu = (tr[0][w,:,i]*tr[1][w,:,j]*weights).sum().item()/den
                    raw[w,r] += 16*prob*((prior-target)**2-(mu-target)**2)/(17*n)
            assert abs(ans-raw).max() < 2e-5


def product_range(*sizes):
    return np.ndindex(*sizes)


if __name__ == '__main__':
    audit()
    print('Direct held-out score checks passed')
