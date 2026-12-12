"""Recover anonymous services from integer price counts. All signs checked over Q."""
from itertools import product, permutations, combinations
from math import ceil, comb, log
import numpy as np
from sympy import Matrix


def signs(s):
    return np.array(list(product([-1, 1], repeat=s)), dtype=np.int64)


def solve(numer, denom=1):
    assert np.all(numer % denom == 0)
    return numer // denom


def basis_inv(mat):
    """Independent columns and a right inverse represented by numerator and scale."""
    sy = Matrix(mat.tolist())
    cols = list(sy.rref()[1])
    if len(cols) < len(mat):
        raise ValueError("rank")
    inv = sy[:, cols].inv()
    d = int(abs(inv.det())**-1)
    num = np.array((d*inv).tolist(), dtype=np.int64)
    assert np.array_equal(mat[:, cols]@num, d*np.eye(len(cols), dtype=np.int64))
    return cols, num, d


def anonymous(count, s):
    """Neither the taste entries nor the routes are provided."""
    aug = np.vstack([np.ones(count.shape[1], dtype=np.int64), count])
    # Work with a small subset of linearly independent observed rows.
    rows = list(Matrix(aug.T.tolist()).rref()[1])
    if len(rows) != s+1:
        raise ValueError("rank")
    a = aug[rows]
    cols, num, d = basis_inv(a)
    anchors = np.column_stack((np.ones(2**s, dtype=np.int64), signs(s)))
    def bound(mat):
        return int(np.max(np.abs(mat)))
    assert (s+1)**2 * bound(num) * bound(a) < 2**62
    recon = anchors@num@a
    # Keep one orientation only, remove the constant row.
    ok = (np.abs(recon) == d).all(axis=1) & (recon != d).any(axis=1)
    if ok.sum() != s:
        raise ValueError("extra corners")
    routes = solve(recon[ok], d)
    z = np.vstack([np.ones(count.shape[1], dtype=np.int64), routes])
    cols, num, d = basis_inv(z)
    assert (s+1)*2*s*bound(num) < 2**62
    coeff = solve(2*count[:, cols]@num, d)
    assert np.array_equal(coeff@z, 2*count)
    return routes, coeff[:, 0], coeff[:, 1:]


def reverse(count, s):
    m,t = count.shape
    diff = (count[:, 1:] - count[:, [0]])
    cols = list(Matrix(diff.tolist()).rref()[1])
    if len(cols) != s:
        raise ValueError("rank")
    a = diff[:, cols].T
    rows, num, d = basis_inv(a)
    assert s**3*int(np.max(np.abs(num))) < 2**62
    cells = np.array(list(product([-1,0,1], repeat=s)), dtype=np.int64)
    # Filter on unused rows incrementally.
    extra = sorted(set(range(m)) - set(rows))
    co = cells@num
    for i in range(0, len(extra), 8):
        w = co @ a[:, extra[i:i+8]]
        co = co[((np.abs(w)==d)|(w==0)).all(axis=1)]
    ternary = solve(co@a, d)
    hit = ternary[np.arange(len(ternary)), (ternary!=0).argmax(axis=1)]
    cols = ternary[hit>0]
    if len(cols)>s:
        if comb(len(cols),s)>1500:
            raise ValueError("cap")
        options = []
        for selection in combinations(range(len(cols)),s):
            z = cols[list(selection)]
            try:
                rows,num,d = basis_inv(z)
            except ValueError:
                continue
            assert 2*s*s*int(np.max(np.abs(num))) < 2**62
            frac = 2*num.T @ (count[rows]-count[rows, [0]][:, None])
            r = frac+d-frac.max(axis=1,keepdims=True)
            if not (np.abs(r)==d).all():
                continue
            r = solve(r,d)
            c = 2*count[:,0]-z.T@r[:,0]
            n_active = np.abs(z).sum(axis=0)
            if not ((c>=n_active)&(c<=2*s-n_active)&((c-n_active)%2==0)).all():
                continue
            assert np.array_equal(2*count,c[:,None]+z.T@r)
            options.append((r,c,z.T,True))
            if len(options)>1:
                raise ValueError("alternative")
        assert options
        return options[0]
    if len(cols) != s:
        raise ValueError("extra columns")
    rows,num,d = basis_inv(cols)
    proj = solve(2*num.T @ (count[rows]-count[rows, [0]][:, None]), d)
    baseline = 1-proj.max(axis=1)
    r = proj+baseline[:,None]
    assert np.all(np.abs(r)==1)
    c = 2*count[:,0]-cols.T@baseline
    assert np.array_equal(2*count,c[:,None]+cols.T@r)
    return r,c,cols.T,False


def adaptive(dmat, tastes):
    result, checks = [], 0
    for pair in range(dmat.shape[1]):
        table = np.vstack([dmat.T, -dmat.T])
        k = np.arange(len(table))
        while len(k)>1:
            counts = np.stack([(table[k]==i).sum(axis=0) for i in [-1,0,1]])
            # Ask both sides at a coordinate minimizing largest survivor list.
            i = counts.max(axis=0).argmin()
            assert counts[:,i].max()<len(k)
            answer = tastes[i,pair,0]-tastes[i,pair,1]
            checks += 2
            k = k[table[k,i]==answer]
        result.append((k[0]%dmat.shape[1], 1 if k[0]<dmat.shape[1] else -1))
    return result, checks


def names(dmat, anchor):
    # anchor contains only likes for port one, in named order.
    q = len(anchor)
    result = []
    for tastes in anchor.T:
        possible = [(j, a) for j in range(dmat.shape[1]) for a in (1,-1)
                    if np.all(dmat[:q,j]*a*(2*tastes-1) >= 0)]
        if len(possible) != 1:
            return None
        result.append(possible[0])
    return result


def trial(rng, s, t, rev):
    m = 6*s
    tastes = rng.integers(0, 2, size=(m, s, 2), dtype=np.int64)
    true_signs = 2*rng.integers(0, 2, size=(s, t), dtype=np.int64)-1

    def post(x):
        return sum(np.where(x[j] > 0, tastes[:, j, 0, None], tastes[:, j, 1, None])
                   for j in range(s))

    try:
        if rev:
            r, c, dmat, repaired = reverse(post(true_signs), s)
        else:
            r, c, dmat = anonymous(post(true_signs), s)
    except ValueError as e:
        return str(e), None
    # Check every archival intersection size for pairs.
    assert np.array_equal(r.T@r, true_signs.T@true_signs)
    # Once recognized, issue and read ALL possible new routes.
    new_signs = signs(s).T
    rows, num, d = basis_inv(dmat.T)
    predictions = solve(num.T@(2*post(new_signs)[rows]-c[rows,None]), d)
    assert np.all(np.abs(predictions)==1)
    if rev:
        mapping, total = adaptive(dmat,tastes)
        assert np.array_equal([a*predictions[j] for j,a in mapping], new_signs)
        return ("repaired" if repaired else "named"), total
    for q in range(1, min(m, ceil(12*log(s)))+1):
        mapping = names(dmat, tastes[:q, :, 0])
        if mapping:
            assert np.array_equal([a*predictions[j] for j, a in mapping], new_signs)
            return "named", q
    return "anonymous", None


def check_bounds():
    # Exhaust every partial assignment matrix up to 4 pairs, excluding empty lists
    # at construction. Compare powered integer forms of the permanent inequality.
    from math import factorial
    n = 4
    all_perms = np.array(list(permutations(range(n))))
    sets = np.array([[(j>>k)&1 for k in range(n)] for j in range(1, 2**n)])
    n_cases = 0
    for i in range(len(sets)):
        a = sets[np.array([(i,)+t for t in product(range(len(sets)), repeat=n-1)])]
        sizes = a.sum(axis=2)
        perms = a[:, np.arange(n), all_perms].prod(axis=2).sum(axis=1)
        for p, row in zip(perms, sizes):
            right = 1
            for r in row:
                right *= factorial(int(r))**(12//int(r))
            assert int(p)**12 <= right
            n_cases += 1
    print("matching inequality", n_cases)


def check_queue():
    # Information in a buyer's total on seeing q selected tastes.
    for s in range(2, 65):
        def entropy(n):
            return -sum(p*log(p) for j in range(n+1) if (p := comb(n, j)/2**n))
        before = entropy(s)
        for q in range(1,s):
            assert before-entropy(s-q) <= sum(1/(s-j) for j in range(q)) + 1e-12
    print("selected-entry checks", 64*63//2)


if __name__ == "__main__":
    import sympy
    print("sympy",sympy.__version__)
    check_queue()
    check_bounds()
    for rev in [False,True]:
        rng = np.random.default_rng(30120)
        print("reverse", rev)
        for s in (6,10):
            for t in (s+1, s+4, 2*s, 6*(s+1)):
                data = [trial(rng, s, t, rev) for _ in range(40)]
                names_used = [q for _, q in data if q]
                print(s,t, {k: sum(case==k for case,_ in data)
                           for k in ["rank","extra corners","alternative","cap","repaired","anonymous","named"]},
                      np.mean(names_used) if names_used else None)
