"""P5-C001. Perturbations for two standards of seller expertise. Theorem 56."""
from network_test import np, lifted, flows, U, rotation
from scipy.optimize import brentq


def check(edges, p, target, personal, eps, eta, actual):
    c = p/eps if actual else p*(1/eps+personal/eta)
    W = lifted(edges, c/c.sum())
    n = len(W)//2
    s, t = target
    normalized, _, voltage = flows(W, s, t)
    R = normalized/c.sum()
    a = (voltage-voltage[t+n])/normalized
    u = (a[:n]-a[n:])/2
    v = (a[:n]+a[n:])/2
    use_rotation = u[s]+u[t] < .5
    step = min(.25, np.sqrt(R))
    old = U/8
    new = [old @ rotation(step*v[i]) if use_rotation else old*np.exp(step*u[i])
           for i in range(n)]
    base = 4*old@old.T
    loss, miss, achieved = 0., 0., 0.
    for (i,j), mass, granular in zip(edges, p, personal):
        other = 4*new[i]@new[j].T
        inverse = lambda x: (1/x).mean()
        q = .5 if granular else brentq(
            lambda t: inverse(t-other)-inverse(.5-base), .38,.62)
        for sign in (-1,1):
            V = .5-sign*base
            V2 = q-sign*other
            assert .36 < V2.min() <= V2.max() < .64
            if granular:
                price, optimal = V/2, V2/2
            else:
                price, optimal = .5/inverse(V), .5/inverse(V2)
                assert abs(price-optimal) < 1e-11
            revenue = lambda x, b: x*(1-x/b)
            old_cut = price/V
            true_cut = price/V2
            income = lambda w: V2*(1-w*w)/2-price*(1-w)
            buyer = (income(true_cut)-income(old_cut)).mean()
            ideal = (revenue(optimal,V2)-revenue(price,V2)).mean()
            # Buyers actually use V at every price. Test a grid of possible deviations.
            grid = np.linspace(.18,.32,121)[:,None,None]
            advance = revenue(grid,V).mean(axis=(1,2)) - revenue(price,V).mean()
            assert advance.max() < 1e-12
            if granular:
                assert np.isclose(ideal, 2*buyer, atol=1e-12)
            else:
                assert abs(ideal)<1e-12
            loss += mass*buyer/2
            miss += mass*ideal/2
            achieved += mass*max(0.,advance.max())/2
    gap = np.linalg.norm(new[s]@new[t].T-old@old.T)
    assert gap >= .004*step and loss <= eps and achieved <= 1e-12
    assert actual or miss <= eta
    return R, use_rotation, gap, loss, miss


if __name__ == "__main__":
    tri = [(0,1),(1,2),(2,0)]
    bridge = tri + [(3,4),(4,5),(5,3),(2,3)]
    freq = np.array([.495,.01,.495])
    for edge in (None,0,1):
        ans = check(tri,freq,(0,0),np.arange(3)==edge,1e-4,1e-4/99,False)
        print("individual fee on",edge,"R/eps",ans[0]*1e4)
    rng = np.random.default_rng(6112)
    test = []
    for edges, st in [(tri,(0,0)), (bridge,(0,5))]:
        for _ in range(32):
            p = rng.dirichlet(np.ones(len(edges)))
            personal = rng.random(len(edges)) < .5
            for ratio in (1,99):
                for actual in (True,False):
                    test.append(check(edges,p,st,personal,1e-5,1e-5/ratio,actual))
    print(len(test),"checks, rotations",sum(int(z[1]) for z in test))
