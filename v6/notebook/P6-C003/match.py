"""Assigned reuse, independent restarts and physical controls for the four-good market."""
from routes import *
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist

NFILE = 256
# (a,b,c,j) exhaustive. All methods use the learned last operation unless indicated.
METHODS = ('raw','bid','nearest','allbid','hidden','tallies','diff','pca','keep','ols','physical')


def law(x, a):
    return x[:,torch.cat([A^a,4+(A^a)])]


def files(seed):
    r = torch.Generator().manual_seed(720000 + seed)
    cal = cases(1024, r)
    x = cases(NFILE//4,r)
    closed = torch.cat([law(x,a) for a in range(4)])
    return cal, (closed[torch.randperm(NFILE, generator=r)], cases(NFILE, r))


def regression(h, y):
    """Pick regularization by held-out physical prediction on primitive files only."""
    x = h.double().numpy()
    y = y.double().numpy()
    mid = len(x)//2
    mean, target = x[:mid].mean(0), y[:mid].mean(0)
    x, y = x-mean, y-target
    u, s, vt = np.linalg.svd(x[:mid],full_matrices=False)
    best = None
    for lam in [0.,1e-7,1e-5,1e-3,.01,.1]:
        shrink = np.divide(s,s*s+lam*s[0]**2,out=np.zeros_like(s),where=s>s[0]*1e-5)
        coef = (vt.T * shrink) @ (u.T @ y[:mid])
        mse = np.mean((x[mid:]@coef-y[mid:])**2)
        if best is None or mse < best[0]:
            best = mse, coef
    return torch.as_tensor(best[1],dtype=h.dtype), float(best[0])


def cost(x, y, greedy=False):
    c = cdist(x.double().numpy(),y.double().numpy(),'sqeuclidean')
    row = np.arange(len(x))
    if greedy:
        ix = c.argmin(1)
    else:
        i, ix = linear_sum_assignment(c)
        assert np.array_equal(i,row) and np.unique(ix).size==len(x)
    return torch.tensor(ix), float(c[row,ix].mean()**.5)


def rms(r):
    return float(r.double().square().sum(-1).mean().sqrt())


def rms_attained(net, x, book, which):
    # Inference chooses a permutation from prices. True rates only enter audits.
    h = net.e(x)
    d = net.d(h)
    y = targets(x)
    files = torch.stack([net.trade(h,a) for a in range(4)])
    out = net.d(files)
    moves, facts = {}, {}
    old = table(book)
    for a in range(4):
        m = old[a]
        p = out[a]
        ip, err = cost(p[:,m], d[:,m])
        _, delta = cost(y[:,A^a][:,m],y[:,m])
        first = rms((p-y[:,A^a])[:,m])
        bare = rms((d-y)[:,m])
        actual = rms((y[ip]-y[:,A^a])[:,m])
        assert actual <= first + bare + err + 1e-5
        assert err <= first + bare + delta + 1e-5
        facts[a] = (first, bare, err, delta, actual)
        for method, curr, prev, greedy in [
            ('bid',p[:,m],d[:,m],False),('nearest', p[:,m],d[:,m],True),
            ('allbid',p,d,False),('hidden',files[a],h,False)] + [
                (name, files[a]@coef, h@coef,False) for name,coef in which.items()]:
            moves.setdefault(method,[]).append(ip if method=='bid' else cost(curr,prev,greedy)[0])
    return dict((k,torch.stack(v)) for k,v in moves.items()), out, np.array(list(facts.values()))


def extract(net, h):
    norm = h.double()
    mu = norm.mean(0)
    centered = norm-mu
    read = net.d.weight.double().T
    p = centered @ read
    unit = torch.linalg.svd(centered, full_matrices=False).Vh[:4].T
    keep = read @ torch.linalg.pinv(read)
    ols = read @ (torch.linalg.pinv(p) @ centered)
    assert torch.allclose(ols @ read, read, atol=2e-6)
    assert torch.allclose(keep @ read, read, atol=2e-6)
    return mu.float(), {'pca':(unit @ unit.T).float(), 'keep':keep.float(), 'ols':ols.float()}


@torch.no_grad()
def trial(net, x, book, cal):
    # Directly altering learned states, or calling one more operation on a matched state.
    h = net.e(x)
    t = targets(x)
    sel, k = access(3,book)
    ok = sel.all(1)
    d = net.d(h)
    cal_h = net.e(cal)
    tallies, tmse = regression(cal_h, cal)
    diff, dmse = regression(cal_h, cal[:,:4]-cal[:,4:])
    mu, maps = extract(net, h)
    moves, out, facts = rms_attained(net,x,book,dict(tallies=tallies,diff=diff))
    results = {}
    # Enumerating a,b,c,j in that order. Table indexed by first two trades and original file.
    ab = torch.cartesian_prod(A,A)
    y = t[:,k]
    w = paths(3)
    first, bare, assignment, delta, act = facts.T
    a,b,c = w[:,:3].T.numpy()
    bnd = first[c]+(first+bare+assignment)[a]+(first+bare+assignment)[b]
    proof = SCALE*bnd**2
    for method in METHODS:
        if method=='physical':
            predicted = d[:,k]  # analytic law on bare bids, no realignment
        elif method in moves:
            perm = moves[method]
            rr = perm[ab[:,1,None],perm[ab[:,0]]]
            predicted = out[:,rr,:].permute(2,1,0,3).reshape(len(x),-1)
        else:
            def reset(m):
                if method=='raw':
                    return m
                out = (m-mu) @ maps[method] + mu
                if method in ('ols','keep'):
                    assert (net.d(out)-net.d(m)).abs().max()<.001
                return out
            ma = torch.stack([net.trade(h,i) for i in range(4)])
            mb = torch.stack([net.trade(reset(ma), i) for i in range(4)],1)
            mc = torch.stack([net.trade(reset(mb), i) for i in range(4)],2)
            predicted = net.d(mc).permute(3,0,1,2,4).reshape(len(x),-1)
        loss = (predicted.clip(-5,5)-y).square().mean(0)*SCALE
        if method=='bid':
            assert np.all(loss.numpy()[ok] <= proof[ok]+.0001)
        results[method] = [float(loss[ok].mean()), float(loss.mean())]
    return np.asarray([results[m] for m in METHODS]), facts, float(proof[ok].mean()), [tmse,dmse]
