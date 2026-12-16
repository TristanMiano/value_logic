"""Physical rollouts, coverage theorem and action units. P6-C003."""
from routes import *


def check_design():
    signs = np.ones((4, 4)) - 2 * np.eye(4)
    assert np.array_equal(signs @ signs.T, 4 * np.eye(4))
    x = cases(12, torch.Generator().manual_seed(941))
    # Switch old to new project, one equally likely route and signed rewards.
    probs = (4*x.numpy() + 5)/10
    corr = (probs[:, :4] - probs[:, 4:]) @ signs / 4
    assert np.allclose(corr, targets(x).numpy()/5, atol=1e-7)
    for name, ds in BOOKS.items():
        tab = np.zeros((4, 4), bool)
        u = torch.tensor([(d+.5)/len(ds) for d in range(len(ds))])
        a, j = schedule(A[:, None], u, name)
        for row in range(4):
            for d in range(len(ds)):
                first, last = int(a[row, d]), int(j[row, d])
                assert first ^ last == row
                assert (last ^ [0, 2, 3, 1][first]) == ds[d]
                tab[first, last] = True
        assert all(tab.sum(i).tolist() == [len(ds)]*4 for i in range(2))
        assert np.array_equal(tab, table(name).numpy())
    # If b is the normalized clipped bid, regret given price z is 3*(z-b)^2 dollars.
    for z in [-.8, -.2, .0, .5, .8]:
        for t in [-12, -3, 0, 3, 12]:
            fee = np.arange(-9999, 10000, 2) / 10000
            exact = 1200*np.mean((z-fee)*((fee < z).astype(int) - (fee < t/5).astype(int)))
            assert abs(exact - SCALE*(5*z - np.clip(t, -5, 5))**2) < 1e-10
    assert abs(12 * np.var(np.arange(-4, 5)/4) * 2 - 10) < 1e-10


def check_orders():
    # A trade sends physical outcome i to outcome i XOR a. Cash out *after* the last.
    x = cases(73, torch.Generator().manual_seed(445))
    net = Trader()
    with torch.no_grad():
        net.e.weight.copy_(torch.cat((H/2, -H/2), dim=1))
        net.d.weight.copy_(EYE)
        for name in ['full', 'red', 'blue', 'green', 'small']:
            for a in range(4):
                net.f[a].copy_(EYE[A ^ a] * table(name)[a].float()[None, :])
            for m, e in enumerate(errors(net, x, 4)):
                ok, k = access(m, name)
                ideal = targets(x).numpy()**2
                for i, w in enumerate(product(range(4), repeat=m+1)):
                    label = list(range(4))
                    for a in w[:-1]:
                        label = [v ^ a for v in label]
                    source = label.index(w[-1])
                    assert k[i] == source
                    for t in range(m):
                        # Which good did that source become in the post-trade file?
                        b = source
                        for a in w[:t+1]:
                            b ^= a
                        assert bool(ok[i,t]) == bool(table(name)[w[t], b])
                    assert abs(float(e[i]) - (0 if ok[i].all() else 12*ideal[:,source].mean())) < 2e-5
    # Extra guard against a reversal hidden by commutativity in the exact world.
    arbitrary = Trader(9, "shared.deep")
    e = errors(arbitrary, x, 3)[3]
    for i, (a, b, c, j) in enumerate(product(range(4), repeat=4)):
        with torch.no_grad():
            z = arbitrary.e(x)
            for d in [a,b,c]:
                z = arbitrary.trade(z,d)
            err = arbitrary.d(z)[:,j].clip(-5., 5.) - targets(x)[:,j^a^b^c]
            assert abs(float(err.square().mean()*12-e[i])) < 1e-5


if __name__ == "__main__":
    check_design()
    check_orders()
    print("Payment, schedule, forward physical rollouts, missing rows and application order agree.")
