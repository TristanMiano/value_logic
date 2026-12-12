"""Additional algebra checks, including rotation and changing sector sizes.
Codex (GPT-6.3 Astra), P5-C001. No independent data.
"""
from network_test import np, check_graph, flows


def main():
    # A rare bridge linking two strong triangles.
    edges = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 3)]
    W, _, _, _ = check_graph("bridge", edges, [.165]*6 + [.01])
    res, _, volt = flows(W, 0, 5)
    t = (volt - volt[11])/res
    rotate = (t[0]+t[6]-t[5]-t[11])/2
    print("bridge R and rotation fraction", res, rotate)
    assert rotate > .5
    rng = np.random.Generator(np.random.PCG64(958))

    def system(sizes):
        out = []
        for s in sizes:
            m = rng.normal(size=(s, 3))
            q, _ = np.linalg.qr(m-m.mean(0))
            out.append(q * rng.uniform(.075, .14, size=(1, 3)))
        return out

    resistances = {(i, j): flows(W, i, j)[0] for i in range(6) for j in range(6)}
    count = 0
    for _ in range(64):
        sizes = rng.integers(4, 10, size=6)
        x, y = system(sizes), system(sizes)
        if rng.random() < .5:
            y = [a + .001*b for a, b in zip(x, y)]
        A = [np.linalg.pinv(a) @ b for a, b in zip(x, y)]
        D = [(np.linalg.pinv(b) @ a).T for a, b in zip(x, y)]
        err = lambda i, j: x[i]@x[j].T - y[i]@y[j].T
        sq = lambda m: np.linalg.norm(m)**2
        e = sum(W[i, 6+j]*sq(err(i, j)) for i, j in resistances)
        mapped = sum(W[i, 6+j]*sq(D[j]-A[i]) for i, j in resistances)
        sv = np.concatenate([np.linalg.svd(a, compute_uv=False) for a in x+y])
        cond = max(sv)/min(sv)
        for (i, j), R in resistances.items():
            assert np.allclose(D[j]-A[i], np.linalg.pinv(x[i])@err(i, j)@np.linalg.pinv(y[j]).T)
            assert sq(D[j]-A[i]) <= R*mapped*(1+1e-9)
            assert sq(err(i, j)) <= R*e*(cond**4 + 2*cond**2)
            count += 1
    print("checked rectangular comparisons", count)


if __name__ == "__main__":
    main()
