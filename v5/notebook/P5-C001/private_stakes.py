"""P5-C001. Shape recovery and sign ambiguity checks for Theorem 48."""
from itertools import combinations, product
from network_test import np, lifted, flows, U


def volume(a, r):
    return np.prod(np.linalg.svd(a, compute_uv=False)[:r])**(1/r)


def geometry():
    rng = np.random.Generator(np.random.PCG64(58933))
    edges = list(combinations(range(5), 2))
    W = lifted(edges, np.full(len(edges), .1))
    checked = 0
    for r in [1, 2, 3, 4]:
        for _ in range(12):
            x = []
            for i in range(5):
                a = rng.normal(size=(r + i + 1, r))
                q, _ = np.linalg.qr(a-a.mean(0))
                x.append(q * rng.uniform(.015, .065, size=r))
            data = {}
            for i, j in edges:
                # Center two unknown additive column and row terms in price.
                M = x[i] @ x[j].T
                assert np.isclose(volume(M, r), volume(x[i], r)*volume(x[j], r))
                c = rng.uniform(.05, 1.)*rng.choice([-1, 1])
                a, b = M.shape
                price = (.5 + rng.uniform(-.03, .03, (a, 1))
                         + rng.uniform(-.03, .03, (1, b)) - c*np.sqrt(a*b)*M)
                assert 0 < np.min(price) and np.max(price) < 1
                Q = -(price-price.mean(0)-price.mean(1, keepdims=True)+price.mean())
                q = Q / volume(Q, r)
                data[i, j] = q
                data[j, i] = q.T
            for i, j in product(range(5), repeat=2):
                _, paths, _ = flows(W, i, j)
                # Test along one path. Tensor products cancel polarity.
                path = paths[0][1]
                out = np.eye(x[i].shape[0]**2)
                for k, (a, b) in enumerate(zip(path, path[1:])):
                    f = data[a, b] if k%2 == 0 else np.linalg.pinv(data[b, a], rcond=1e-10)
                    out = out @ np.kron(f, f)
                true = x[i]@x[j].T/(volume(x[i], r)*volume(x[j], r))
                assert np.allclose(out, np.kron(true, true), atol=1e-8)
                if i == j:
                    diff = np.outer(U[:, 0], U[:, 0])-np.outer(U[:, 1], U[:, 1])
                    if true.shape == diff.shape:
                        measured = np.sum((x[i] @ x[j].T)*diff)
                        assert np.sign(np.sum(true*diff)) == np.sign(measured)
                checked += 1
    print("rectangular and signed path examples", checked)


def count_compatible(n):
    edges = list(combinations(range(n), 2))
    # All products initially positive times the same rank-two block. The relation
    # around a triangle has to yield a positive self Gram matrix.
    feasible = set()
    for choices in product([-1, 1], repeat=len(edges)):
        signs = dict(zip(edges, choices))
        if all(signs[i, j]*signs[i, k]*signs[j, k] > 0
               for i, j, k in combinations(range(n), 3)):
            feasible.add(choices)
    generated = {tuple(s[i]*s[j] for i, j in edges) for s in product([-1, 1], repeat=n)}
    assert feasible == generated and len(feasible) == 2**(n-1)
    print(n, "sectors,", len(feasible), "of", 2**len(edges), "assignments")


if __name__ == "__main__":
    for n in range(3, 7):
        count_compatible(n)
    geometry()
