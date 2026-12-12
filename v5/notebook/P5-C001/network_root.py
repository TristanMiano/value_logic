"""Additional stress test after network_plan.md. Same paid samples for each estimator.
P5-C001, Codex (GPT-6.3 Astra).
"""
from network_test import np, K, R, COUNT, U, rotation, networks, lifted, flows, sample, evaluate


def root(d):
    ev, vec = np.linalg.eigh((d+d.swapaxes(-1, -2))/2)
    top = vec[..., -R:]
    root = (top * np.sqrt(np.maximum(0., ev[..., None, -R:]))) @ top.swapaxes(-1, -2)
    return root/np.maximum(1., 4*np.linalg.norm(root, axis=(-2, -1), keepdims=True))


def risk(d, true):
    return 500*np.sum((np.clip(K*d, -.25, .25)/K-true)**2, axis=(-2, -1))


def experiment(rng, name, edges, probs, T, mode):
    W = lifted(edges, probs)
    n = len(W)//2
    _, paths, _ = flows(W, 0, 0)
    blocks = []
    for i in range(n):
        base = U @ rotation(.37*i)
        if mode == "equal" or (i == 0 and mode == "changed"):
            scales = [.22, .22]
        elif i == 0:
            scales = [np.sqrt((.22**2+.15**2)/2)]*2
        else:
            scales = [.22, .15] if (i % 2 == 1 or mode == "changed") else [.15, .22]
        blocks.append(base*scales)
    x = np.stack(blocks)
    target = x[0] @ x[0].T
    weights = W[0, n:] / W[0].sum()
    neighbors = np.flatnonzero(weights)
    standin = sum(weights[j]*x[j].T@x[j] for j in neighbors)
    pure = root(x[0] @ standin @ x[0].T)
    limit = risk(pure, target)
    if mode != "changed":
        assert limit < 1e-20
    # Two independent halves, combined before using the path estimator.
    a, _ = sample(rng, x, edges, probs, T//2)
    b, _ = sample(rng, x, edges, probs, T//2)
    y = {key: (a[key]+b[key])/2 for key in a}
    squares = sum(weights[j]*y[0, j]@y[j, 0] for j in neighbors)
    cross = sum(weights[j]*a[0, j]@b[j, 0] for j in neighbors)
    p, z = [risk(root(c), target) for c in (squares, cross)]
    path, se, tuned = np.nan, np.nan, np.nan
    if paths:
        _, u, _ = evaluate(y, paths, target)
        path = u.mean()
        tuned = evaluate(y, paths, target, cutoff=.15**2/2)[1].mean()
        se = (u-p).std(ddof=1)/np.sqrt(COUNT)
    print(name, mode, T, *(f"{val:.5f}" for val in (
        path, p.mean(), z.mean(), se, limit, 500*np.sum(target**2), tuned)))


def main():
    print("graph case T path root cross-root se(path-root) root-limit ignore path-cutoff.01125")
    rng = np.random.Generator(np.random.PCG64(88123))
    for name, edges, p in networks():
        if name not in ["ring3", "thin3", "ring4", "full5"]:
            continue
        modes = ["equal", "changed", "mixture"] if name in ("full5", "ring3", "thin3") else ["equal", "changed"]
        for mode in modes:
            for t in [100_000, 10**6, 10**8]:
                experiment(rng, name, edges, p, t, mode)


if __name__ == "__main__":
    main()
