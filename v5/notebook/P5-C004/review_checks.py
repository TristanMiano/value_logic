"""Adversarial small-instance checks of T182–T190. No random training."""
from itertools import combinations, product
from math import prod, log, ceil
import numpy as np
from scipy.optimize import minimize
from rank_price import binary_rank, bill, buy, objective, signs


def review():
    n = 8
    f = (np.arange(n) + .5) / (2*n)
    choices = np.array(list(product(range(3), repeat=n)), int)
    g, h, b = [(choices == i).mean(axis=1) for i in range(3)]
    charge = (f * (choices == 2)).mean(axis=1)
    identity = gap = 0
    for p in np.arange(65) / 64:
        cost = (1-p)*g + p*h + charge - p*(1-p)
        q = g + b*.5
        expr = (p-q)**2 + g*h + charge - b*b/4
        identity = max(identity, abs(expr-cost).max())
        gap = min(gap, (cost - (p-q)**2).min(), (8*cost - (b-2*min(p,1-p))**2).min())
    assert identity < 1e-11 and gap > -1e-11
    print("Fee-interval policies x probabilities", len(choices)*65, identity, gap)


def wait_times():
    # Evaluate day-by-day costs for the rule of T183 by propagating
    # distributions on counts. Compare to the infinite waiting-block charge.
    W = np.array(list(product([0, 1], repeat=2)))
    pair = np.c_[W, W[:, 0] ^ W[:, 1]]
    laws = [np.array(x) for x in [[1, 0, 0, 0], [.997, .001, .001, .001],
                                  [.57, .4, .01, .02], [.1, .2, .3, .4]]]
    greatest = -10
    for i, P in enumerate(laws):
        p = P @ pair
        for mu in [np.array(x) for x in [[1, 0, 0], [.01, .5, .49], [.4, .3, .3]]]:
            trajectories = {(0, 0, 0, 0): 1.}
            waiting = trajectories
            def terms(key):
                q = (key @ pair+1)/(sum(key)+2)
                return ((p-q)**2) @ mu, 2*np.minimum(q, 1-q) @ mu

            def advance(dist, repeat):
                nxt, loss = {}, 0
                for a, prob in dist.items():
                    r, c = terms(a)
                    loss += prob*r/(c if repeat else 1)
                    if not repeat:
                        nxt[a] = nxt.get(a, 0) + prob*(1-c)
                    for j, w in enumerate(P):
                        if w:
                            u = list(a)
                            u[j] += 1
                            dest = tuple(u)
                            nxt[dest] = nxt.get(dest, 0) + prob*w*(1 if repeat else c)
                assert abs(sum(nxt.values())-1) < 1e-10
                return nxt, loss
            horizon = 14
            fixed = free = 0
            for k in range(horizon):
                trajectories, r = advance(trajectories, False)
                waiting, s = advance(waiting, True)
                fixed += r
                free += s
                greatest = max(greatest, s-.5/(1+k))
                assert fixed <= free + 1e-10
                if mu[0] == 1:
                    assert s <= .5/(1+k) + 1e-10
    print("T183 daily vs complete-period paths", len(laws)*3*horizon,
          "largest per-period excess over half harmonic", greatest)


def cone():
    rng = np.random.default_rng(71033)
    integer_tests = opt_tests = 0
    worst = 0.
    for masks in [(1, 2, 3), (1, 2, 3, 4), (1, 2, 4, 8), (1, 2, 5, 6)]:
        candidates = np.array(list(product(range(6), repeat=len(masks))))
        costs = np.array([bill(masks, y) for y in candidates])
        full_rank = binary_rank(masks)
        assert all(costs >= candidates.max(axis=1))
        for _ in range(50):
            price = rng.uniform(.075, .25)
            n = rng.integers(0, 13, size=len(masks))
            y = buy(masks, n, 5, price)
            # If unconstrained depth exceeds 5, layerwise optimization
            # of the first five levels should still give the best capped file.
            cost = objective(masks, n, np.minimum(5, y), 5, price)
            opt = (costs * price + np.log1p(n / (5+candidates)).sum(axis=1)).min()
            assert abs(cost-opt) < 1e-10
            integer_tests += 1

        vertices = []
        for B in combinations(range(len(masks)), full_rank):
            if binary_rank([masks[j] for j in B]) == full_rank:
                vertices.append([int(j in B) for j in range(len(masks))])
        A = np.c_[np.array(vertices), -np.ones(len(vertices))]
        price = .0367339
        n = np.zeros(len(masks))
        last = n.copy()
        value = 0
        for j in rng.integers(0, len(n), size=45):
            n[j] += 1
            y = buy(masks, n, 5, price, True)
            assert min(y-last) >= -1e-8
            cost = objective(masks, n, y, 5, price)
            assert cost - value >= np.log1p(1/(5+n[j]-1+y[j])) - 1e-11
            last, value = y, cost
            res = minimize(lambda z: z[-1]*price+np.log1p(n/(5+z[:-1])).sum(),
                           np.zeros(len(n)+1)+1., constraints={'type': 'ineq',
                           'fun': lambda z: -A@z, 'jac': lambda z: -A},
                           bounds=[(0, None)]*(len(n)+1),
                           method="SLSQP", options=dict(ftol=1e-12, maxiter=400))
            assert res.success, res.message
            worst = max(worst, abs(res.fun-cost))
            assert worst < 1e-7
            opt_tests += 1
    print("T186 pricing integer and continuous vs independent searches",
          integer_tests, opt_tests, "max objective gap", worst)


def leaves():
    """Vary question, address and readout using past bits. Differentiate
    probabilities of the entire history independently of the per-address proof.
    """
    rng = np.random.default_rng(304961)
    k, sources = 3, 3
    D = 1 << k
    X = np.array(list(product(range(D), repeat=sources)))
    H = signs(k)[1:]
    U = np.ones(D)/D
    largest = trace_ratio = largest_pct = 0
    indep = [np.array(B) for B in combinations(range(1, D), k) if binary_rank(B) == k]
    limited = 0
    for trial in range(192):
        # arbitrary distinct signal laws, a spike and several nonzero tilts
        f = rng.uniform(-.15, .15, size=D)
        f -= f.mean()
        P = (1+f)*U/2
        P[0] += .5
        truth = P[X].prod(axis=1)
        individual = np.stack([H[:, X[:, a]].T / (2*D*P[X[:, a], None]) for a in range(sources)])
        leaf_lists = []
        def branch(ix, level, last):
            if level == 9 or len(ix) == 1 or (level and rng.random() < .09):
                leaf_lists.append((ix, level))
                return
            a = (last+1+rng.integers(2)) % sources
            # Arbitrary question, including uninformative and singleton replies.
            feature = X[ix, a] if trial < 144 else X[ix, a] >> 1
            yes = rng.integers(0, 2, D)[feature]
            for answer in [0, 1]:
                sub = ix[yes == answer]
                if len(sub):
                    branch(sub, level+1, a)
        branch(np.arange(len(X)), 0, 0)
        depth = sum(truth[ix].sum()*j for ix, j in leaf_lists)
        trace = np.zeros_like(H[:, 0])
        indirect = trace.copy()
        b = 0.
        for ix, _ in leaf_lists:
            mass = truth[ix].sum()
            prob = truth[ix]/mass
            contrib = individual[:, ix].transpose(0, 2, 1) @ prob
            lists = [np.unique(X[ix, a]) for a in range(sources)]
            b = max(b, *(np.log2(D/len(S)) for S in lists))
            assert prod(map(len, lists)) == len(ix)
            score = np.array([H[:, S].sum(axis=1)/(2*D*P[S].sum()) for S in lists])
            assert abs(score-contrib).max() < 1e-10
            # direct derivative of the full-history probability
            resp = (prob[:, None]*individual[:, ix].sum(axis=0)).sum(axis=0)
            trace += mass * resp**2
            indirect += mass * (score**2).sum(axis=0)
        largest = max(largest, abs(trace-indirect).max())
        assert largest < 1e-10
        largest_pct = max(largest_pct, max(trace[B-1].sum() for B in indep)/(depth*8*log(2)))
        if b > 0:
            trace_ratio = max(trace_ratio, trace.sum()/(4*depth*(2**b-1)/b))
            limited += b < k
        assert largest_pct <= 1 and trace_ratio <= 1
    assert limited >= 40
    print("T186-187 interactive trees", trial+1, "score gap", largest,
          "independent and trace fractions", largest_pct, trace_ratio, "strict list limit", limited)


def templates():
    cnt = 0
    for k in range(3, 11):
        D = 1 << k
        H = signs(k)
        assert abs(H @ H.T - D*np.eye(D)).max() == 0
        for l in range(2, k, 2):
            r = 1 << l
            s = np.array([(-1)**sum((a >> i & 3) == 3 for i in range(0, l, 2))
                          for a in range(D)])
            f = .25*np.sqrt(r/D)*(s-s.mean())
            theta = H[1:]@f/D
            assert np.allclose(np.abs(theta[:r-1]), .25/np.sqrt(D))
            assert np.max(np.abs(theta[r-1:])) < 1e-10
            assert abs(np.abs(f).mean()/2 - .125*np.sqrt(r/D)*(1-1/r)) < 1e-10
            laws = (1 + np.array([f, -f]))/(2*D)
            laws[:, 0] += .5
            assert np.allclose(laws @ ((1+H[1:])/2).T, .75+np.array([theta, -theta])/4)
            assert abs(np.diff(laws @ (s == 1))[0]) > .04*np.sqrt(r/D)
            cnt += 1
    print("T188 and T190 pairs", cnt)


if __name__ == "__main__":
    review()
    wait_times()
    cone()
    leaves()
    templates()
