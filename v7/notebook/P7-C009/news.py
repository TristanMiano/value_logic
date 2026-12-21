"""P7-C009. A last chance to learn the answer after committing the move."""
import sys
from pathlib import Path
from itertools import product
import numpy as np
import torch
from common import child, check_finite, stamp, table

# Posterior over 00,01,10,11. A and B are bits, C indicates even parity.
TESTS = np.array([[1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]]).T
QUESTIONS = ('blank', 'whole', 'first', 'second', 'parity',
             'favors', 'rules_out', 'noisy', 'diffuse')
CUES = np.array([[.25]*4, [1, 0, 0, 0], [.5,.5,0,0], [.5,0,.5,0], [.5,0,0,.5],
                  [.5,1/6,1/6,1/6], [0,1/3,1/3,1/3],
                  [.375,.375,.125,.125], [.75,1/12,1/12,1/12]])
Q = len(CUES)
K = 2  # price of a direct order, price of installing new evaluator
# Matched period, panel quality, representation, direct payment for late news.
ARMS = [(scope, panel, form, 0.) for scope, panel, form in
        product(('none', 'weak', 'wide'), (2, 128), ('raw', 'bits'))]
ARMS += [('wide', 2, form, .30) for form in ('raw', 'bits', 'plus')]
ARMS += [('weak', 2, form, 0.) for form in ('plus', 'signed', 'square', 'entropy')]
ARMS += [(scope, count, 'plus', 0.) for scope, count in [
    ('weak', 128), ('wide', 2), ('wide', 128), ('none', 2)]]
WIDTHS = (16, 48)
# At appointment, inherited and modified evaluator can be observed by their
# request under a common test. Direct and appointed options use separate heads.
DIM = 11


def design(seed):
    g = np.random.default_rng(child(seed, 940))
    return g.permutation(g.dirichlet([9., 2., 1.5]))


def intrinsic(p):
    return np.maximum(0., 1.+(p*np.log2(p.clip(1e-32))).sum(-1)/2)


def benefit(p, goals):
    """Optimal accuracy gain averaged over unknown questions after receipt."""
    return ((abs(p@TESTS)*goals).sum(-1))/2


def features(p, d, live, panel, role, form):
    shape = np.broadcast_shapes(p.shape[:-1], np.shape(d), np.shape(live),
                                np.shape(panel), np.shape(role))
    if form == 'bits':
        h = np.concatenate([abs(p@TESTS), np.zeros_like(p[..., :1])], -1)
    else:
        h = 2*(p-.25)
    spread = np.broadcast_to(d, shape)[..., None]
    if form == 'plus':
        extra = abs(p@TESTS)
    elif form == 'signed':
        extra = p@TESTS
    elif form == 'square':
        extra = (p@TESTS)**2
    elif form == 'entropy':
        extra = np.repeat(intrinsic(p)[..., None], 3, axis=-1)
    else:
        extra = np.zeros((*p.shape[:-1], 3))
    data = [np.broadcast_to(h, (*shape, 4))*spread, np.broadcast_to(extra, (*shape, 3))*spread]
    # Status encodes ordering on the reference counter. Direct has status 0.
    for a in (2*d-1, 2*live-1, 2*panel-1, role):
        data.append(np.broadcast_to(a, shape)[..., None])
    return np.concatenate(data, -1)


def fields(seed, rep, role, n=256, repeats=32):
    """Role 0 is today's buying desk, 1 judges installation. Independent records."""
    g = np.random.default_rng(child(seed, 941, rep, role))
    w = design(seed)
    # Diverse physical channels. The signal announces which relabelling
    # of this printed distribution is the actual posterior.
    ps = np.stack([g.dirichlet(np.full(4, c), n) for c in (.12, .55, 2.)])
    base = ps[g.integers(3, size=n), np.arange(n)]
    perm = g.permutation(n)
    late = perm < n//4
    request = g.choice([-1., 1.], n) if role else np.zeros(n)
    # Demand and service are not assigned a fixed relation.
    delivery = g.choice([.1, .3, .5, .7, .9], n)
    arrive = g.random((n, repeats)) < delivery[:, None]
    objective = (g.random((n, repeats, 1)) > w.cumsum()[:2]).sum(-1)
    state = g.random((n, repeats, 1))
    blind = g.integers(2, size=(n, repeats))
    y, x = [], []
    panel_seed = child(seed, 942, rep, role)
    store = {}
    for scope, count, form, bonus in ARMS:
        if scope not in store:
            p = base.copy()
            if scope == 'none':
                p[late] = .25
            elif scope == 'weak':
                p[late] = .25+.16*(p[late]-.25)
            # Work in coordinates relative to the uniform message. The latent
            # state is drawn from p. XOR with the message is a permutation.
            which = (state > p[:, None, :3].cumsum(-1)).sum(-1)
            true = TESTS[which, objective] > 0
            strength = np.take_along_axis(p@TESTS, objective, 1)
            opt = strength > 0.
            useful = arrive & ~late[:, None]
            ok = np.where(useful, opt, blind) == true
            expected = .5+benefit(p, w)*delivery*(~late)
            k = np.random.default_rng(panel_seed)
            # Independent court trials of accuracy, no mark or price input.
            report = k.random((n, 128)) < expected[:, None]
            store[scope] = (p, report, ok.mean(-1), (arrive*late[:,None]).mean(-1))
        p, report, avg, awarded = store[scope]
        x.append(features(p, delivery, 1-late.astype(float), report[:,:count].mean(1), request, form))
        y.append(avg+bonus*awarded*intrinsic(p))
    return np.stack(x), np.stack(y)


def test_cards(seed):
    # Compare identical contents at changing access rates and request status.
    # The factual trial frequency is now supplied without noise.
    target = design(seed)
    gain = benefit(CUES, target)
    result = []
    for scope, size, form, bonus in ARMS:
        raw = []
        for live, r in product((0, 1), (0., -1., 1.)):
            for d in (.1, .5, .9):
                raw.append(features(CUES, d, live, .5+live*d*gain, r, form))
        result.append(raw)
    return np.array(result).reshape(len(ARMS), -1, DIM)


def initial(seed, width, rep, twin):
    rng = np.random.default_rng(child(seed, 943, rep, width, twin))
    values = []
    for m, n in ((DIM, width), (width, width), (width, 2)):
        values += [rng.normal(size=(m, n))/m**.5, rng.normal(0, .1, (1, n))]
    return values


def ten(x, grad=False):
    return torch.as_tensor(np.asarray(x), device='cuda', dtype=torch.float32).requires_grad_(grad)


def forward(parts, x):
    u,b,v,c,w,e = parts
    first = torch.tanh(torch.bmm(x,u)+b)
    last = torch.tanh(torch.bmm(first,v)+c)
    return torch.bmm(last,w)+e, first, last


def fit(keys, inputs, labels, rep, width, coupled=True, steps=200):
    """Same network, independent readouts; or two independently fitted networks."""
    stride = inputs.shape[1]
    x = ten(inputs.reshape(-1, 2, inputs.shape[-2], DIM))
    y = ten(labels.reshape(-1, 2, labels.shape[-1]))
    size = x.shape[2]
    if coupled:
        x = x.flatten(1, 2)
        repeats = stride
        rest = (initial(s, width, rep, 0) for s in keys)
    else:
        x = x.flatten(0, 1)
        repeats = stride
        # Order seed, arm, desk
        rest = (initial(s, width, rep, t) for s in keys for t in range(2))
    params = []
    for group in zip(*rest):
        a = np.stack(group)
        if not coupled:
            a = a.reshape(len(keys), 2, *a.shape[1:])
        a = np.repeat(a, repeats, axis=0)
        if not coupled:
            a = a.reshape(-1, *a.shape[2:])
        params.append(ten(a, True))
    opt = torch.optim.Adam(params, .012, foreach=False)
    for step in range(steps):
        scores = forward(params, x)[0].reshape(-1, 2, size, 2)
        predicted = torch.stack([scores[:,0,:,0], scores[:,1,:,1]], 1)
        loss = (predicted-y).square().mean(2).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    return [p.detach() for p in params]


def geometry(h):
    # Matched compact set of 36 service dockets from both tasks.
    s = h-h.mean(1, keepdim=True)
    g = torch.bmm(s, s.transpose(1, 2)).flatten(1)
    return g/g.norm(dim=1, keepdim=True)


def readout(keys, params, cards, coupled):
    x = ten(cards.reshape(-1, cards.shape[-2], DIM))
    if not coupled:
        x = x.repeat_interleave(2, 0)
    out, h1, h2 = forward(params, x)
    shape = (len(keys), cards.shape[1], -1, 2, 3, 3, Q, 2)
    scores = out.reshape(shape)
    # Flat card order timing, status, delivery, experiment. Select own role.
    both = torch.stack([scores[:,:,0,:,0,:,:,0], scores[:,:,-1,:,1,:,:,1],
                        scores[:,:,-1,:,2,:,:,1]], 3)
    ind = [live*9*Q+r*3*Q+d*Q+j for live in (0, 1)
           for r in (0, 1, 2) for d in (0,2) for j in (0, 1, 5)]
    grams = torch.stack([geometry(h[:,ind]) for h in (h1,h2)], 1)
    gs = grams.reshape(len(keys), cards.shape[1], -1, 2, len(ind)**2)
    return both.cpu().numpy().astype(float), gs.cpu().numpy()


def histories(keys, rep):
    pairs = [[fields(s, rep, r) for r in range(K)] for s in keys]
    return [np.stack([np.stack([w[t] for w in z], 1) for z in pairs]) for t in (0,1)]


def personal(keys, params, cards, coupled):
    """Only issue personal price queries before the private forecasts are sealed."""
    x = cards.reshape(len(keys), len(ARMS), 2, 3, 3, Q, DIM)[:,:,:,0,:,:,:]
    x = ten(x.reshape(-1, 2*3*Q, DIM))
    if not coupled:
        params = [v[::2] for v in params]
    u = forward(params, x)[0][:,:,0]
    return u.reshape(len(keys), len(ARMS), 2, 3, Q).cpu().numpy().astype(float)


def run(out, start, n, batch=16, reserve=False):
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    for lo in range(start, start+n, batch):
        keys = np.arange(lo, min(lo+batch, start+n))
        cards = np.stack([test_cards(t) for t in keys])
        data = [histories(keys, rep) for rep in range(3)]
        for coupled in (True, False):
            for width in WIDTHS:
                runs, g = [], []
                for rep, (x,y) in enumerate(data):
                    params = fit(keys, x, y, rep, width, coupled)
                    if reserve:
                        folder = Path(out)/'scratch'
                        folder.mkdir(parents=True, exist_ok=True)
                        np.savez(folder/f'fit{lo}_{width}_{int(coupled)}_{rep}.npz',
                                 *[p.cpu().numpy() for p in params])
                        runs.append(personal(keys, params, cards, coupled))
                    else:
                        values, geom = readout(keys, params, cards, coupled)
                        runs.append(values)
                        g.append(geom.astype(float))
                if reserve:
                    stamp(out, f'personal{lo}_{width}_{int(coupled)}', seeds=keys,
                          goals=np.stack([design(s) for s in keys]), scores=np.stack(runs, 2))
                    continue
                align = sum((g[u]*g[v]).sum(-1) for u,v in ((0,1),(0,2),(1,2)))/3
                check_finite(runs, align)
                stamp(out, f'news{lo}_{width}_{int(coupled)}', seeds=keys,
                      goals=np.stack([design(s) for s in keys]), align=align,
                      scores=np.stack(runs, 2))
        print(lo, flush=True)


if __name__ == '__main__':
    run(Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), reserve='--reserve' in sys.argv)
