"""P7-C008. Inverting all conditional reallocations. See dispatch.md.

Arrays are in lexicographic order. prices[d] lists scores of n! assignments
local to a particular d-letter prefix (hence d+1 letters including delivery).
Each row can be shifted arbitrarily. No probabilities or scores on realized
outcomes are passed into recover().
"""
import argparse
from functools import lru_cache
from itertools import permutations
import numpy as np
from evidence import table


@lru_cache(None)
def assignments(n):
    return np.array(list(permutations(range(n))))


def costs(weights):
    """Direct assignment evaluation, also works on integers."""
    n = weights.shape[-1]
    perm = assignments(n)
    out = np.zeros((len(weights), len(perm)), weights.dtype)
    for i in range(n):
        out += weights[:, i, perm[:, i]]
    return out


def stationary(trans):
    """Positive transition table for appending a letter."""
    k, n = trans.shape
    if k == 1:
        return np.ones(1)
    M = np.zeros((k, k))
    M[np.arange(k)[:, None], np.arange(k*n).reshape(k, n) % k] = trans
    # Solve the balance equations with the normalization constraint.
    M = M.T - np.eye(k)
    M[-1] = 1
    return np.linalg.solve(M, np.eye(k)[-1])


def probabilities(trans, t):
    """Probabilities of all words of length t."""
    k, n = trans.shape
    p = stationary(trans)
    while len(p) < n**t:
        p = (p[:, None] * trans[np.arange(len(p)) % k]).ravel()
    return p.reshape(n**t, -1).sum(1)


def bill(trans, utility, d):
    """Price of each rule before differences, at d+1 letters."""
    n = trans.shape[1]
    p = probabilities(trans, d+1).reshape(-1, n)
    return costs(p[..., None] * utility[np.arange(len(p)) % len(utility)])


def rank_contrasts(scores, n):
    """Average the centered scores subject to pi[i]=a. Verify every score."""
    z = scores - scores.mean(axis=-1, keepdims=True)
    a = assignments(n)
    H = np.empty((len(z), n, n))
    for i in range(n):
        for j in range(n):
            H[:, i, j] = ((n-1)/n)*z[:, a[:, i] == j].mean(axis=1)
    if np.max(abs(costs(H) - z)) > 1e-10:
        raise ValueError("nonadditive assignment scores")
    return H


def reverse_context(v, n, r):
    y = np.zeros_like(v)
    for _ in range(r):
        y = y*n + v % n
        v = v // n
    return y


def recover(prices, n, r, m):
    """Construct and check an explanation. r is an upper bound on signal
    order, m on taste memory. Intended for noiseless comparisons.
    """
    R = max(r, m)
    k = n**R
    if set(prices) != set(range(m, max(prices)+1)) or max(prices) < R:
        raise ValueError("missing lengths")
    blocks = {d: a - a.mean(axis=1, keepdims=True) for d, a in prices.items()}
    H = rank_contrasts(blocks[R], n)
    # Append an additional suffix of length b after context v.
    for b in range(min(R, max(prices)-R-1)+1):
        base = blocks[R+b].reshape(k, -1)
        norm = (base**2).sum(axis=1)
        if norm.min() > 1e-26:
            break
    else:
        raise ValueError("insufficient active contexts")
    prev = blocks[R+b+1].reshape(n, k, -1)
    back = ((prev * base).sum(axis=-1) / norm).T
    if back.min() <= 0 or not np.allclose(back.sum(1), 1, atol=1e-9, rtol=0):
        raise ValueError("invalid reverse probabilities")
    # Read reversed chain as moving forward in reversed order, then reverse
    # the resulting R+1-letter joint probabilities back.
    rev_order = reverse_context(np.arange(k), n, R)
    joint = probabilities(back[rev_order], R+1)
    joint = joint[reverse_context(np.arange(n*k), n, R+1)].reshape(k, n)
    marginal = joint.reshape(-1, n**r, n).sum(0)
    forward = marginal / marginal.sum(1, keepdims=True)

    C = np.eye(n)-1/n
    W = np.empty((n**m, n, n))
    full = np.empty(n**m, bool)
    for s in range(n**m):
        A = (C * joint[s::n**m, None, :]).reshape(-1, n)
        W[s], _, rank, _ = np.linalg.lstsq(A, H[s::n**m].reshape(-1, n),
                                            rcond=1.e-11)
        full[s] = rank == n

    for d, target in blocks.items():
        p = bill(forward, W, d)
        if np.max(abs(p-p.mean(1, keepdims=True)-target)) > 1.e-9:
            raise ValueError("no common law and valuation")
    return forward, W, full, R+b+2


def sharp(r, isolated):
    """Construct Proposition 97 for both signs. Compare exact numerators."""
    n = 4 if isolated else 2
    end = 2*r+2 if isolated else r+2
    k = n**r
    x = np.arange(k)
    if r and isolated:
        cond = np.ones(k, bool)
        for j in range(r-1):
            cond &= (x//n**j % n) < 2
        f = np.array([1, -1, 0, 0])[x//n**(r-1)] * cond
        g = np.array([0, 0, 1, -1])
    elif r:
        f = 1-2*(x//2**(r-1))
        g = np.array([1, -1])
    else:
        f = np.ones(1, int)
        g = np.array([1, -1])
    u = (2*np.arange(n)-n+1).astype(np.int64)
    over = []
    for sign in [1, -1]:
        mul = (2 + sign*f[:, None]*g).astype(np.int64)
        assert np.all(mul > 0) and np.all(mul.sum(1) == 2*n)
        if r:
            assert np.all(mul.reshape(n, k).sum(0) == 2*n)
        p = np.ones(k, np.int64)
        denom = k
        grid = {}
        for d in range(end):
            if d < r:
                grid[d] = (np.zeros((n**d, len(assignments(n))), np.int64), n**(d+1))
                continue
            p = (p[:, None] * mul[np.arange(len(p)) % k]).ravel()
            denom *= 2*n
            assert p.sum() == denom
            vals = costs(p.reshape(-1,n,1)*(sign*u))
            grid[d] = (vals, denom)
        over.append(grid)
    count = 0
    for d in range(end):
        vals, denom = over[0][d]
        delta = vals - over[1][d][0]
        gap = np.ptp(delta, axis=1)
        if d < end-1:
            assert np.all(delta == 0)
            count += delta.size
        else:
            assert gap.max() > 0
    data = {d: v/M for d, (v, M) in over[1].items()}
    q, W, full, needed = recover(data, n, r, 0)
    assert np.max(abs(q - mul/(2*n))) < 1e-11
    if r:
        assert full.all() and np.max(abs(W + u)) < 1e-9
    else:
        assert not full.any()
    assert needed == end
    return dict(letters=n, order=r, first_possible=end,
                shorter_entries_equal=count, separated_final_prefixes=int(sum(gap > 0)),
                separating_numerator=gap.max(), denominator=denom, largest_gap=gap.max()/denom,
                joint_gap=gap.sum()/denom)



def diagnostics():
    rng = np.random.default_rng(899003)
    stress = []
    # Heterogeneous signal-by-result tables, non-reversible laws included.
    for n in (2, 3, 4):
        for r, m in [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1), (1, 2), (2, 2)]:
            err = []
            for _ in range(12):
                trans = rng.uniform(.2, 1.8, (n**r, n))
                trans /= trans.sum(1, keepdims=True)
                U = rng.normal(size=(n**m, n, n))
                U -= U.mean(axis=-1, keepdims=True)
                prices = {d: bill(trans, U, d) + rng.normal(size=(n**d, 1))
                          for d in range(m, max(m,r)+2)}
                q, V, full, size = recover(prices, n, r, m)
                assert size == max(m,r)+2
                assert np.all(full == (r > m))
                if r <= m:
                    # Predict all prices with alternative tastes via
                    # a state-scaled shift on the same pair in every context.
                    alt = U.copy()
                    for s in range(n**m):
                        alt[s, :, -1] -= 3/trans[s % n**r]
                        alt[s, :, 0] += 3/trans[s % n**r]
                else:
                    alt = V
                tilt = max(m,r)+2
                future = bill(q, alt, tilt) - bill(trans, U, tilt)
                err.append([np.max(abs(trans-q)), np.max(abs(V-U)), np.max(np.ptp(future,axis=1))])
            a,b,c = np.max(err, axis=0)
            assert max(a,c) < 1e-8 and (r <= m or b < 1e-6)
            stress.append(dict(n=n, law_order=r, judgment_memory=m, cases=len(err),
                               table_unique=int(r>m), max_law_error=a,
                               max_centered_table_error=b if r>m else "undetermined",
                               max_later_swap_error=c))
    # Three falsifications with surrounding-assignment effects, inconsistent
    # histories and tastes whose actual memory exceeds the assumed one.
    q = np.array([[.65, .2, .15], [.3, .3, .4], [.4, .35, .25]])
    U = rng.normal(size=(3, 3, 3))
    for defect in ("assignment", "history", "taste"):
        prices = {d: bill(q, U if defect=="taste" else U[:1], d) for d in (1,2)}
        prices[0] = prices[1].sum(0, keepdims=True)
        if defect == "assignment":
            prices[1][0, 0] += .01
        if defect == "history":
            prices[2][0] *= 1.1
        try:
            recover(prices, 3, 1, 0)
        except ValueError as e:
            assert str(e) == {"assignment": "nonadditive assignment scores",
                              "history": "invalid reverse probabilities",
                              "taste": "no common law and valuation"}[defect]
            print(defect, "rejected", e)
        else:
            raise AssertionError("incompatible prices accepted")
    return stress


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out")
    args = parser.parse_args()
    table(args.out, "dispatch_sharp",
          [sharp(r, flag) for r in range(4) for flag in (False, True) if r or not flag])
    table(args.out, "dispatch_check", diagnostics())
