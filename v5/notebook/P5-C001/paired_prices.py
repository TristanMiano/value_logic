"""P5-C001. Exact fee integrals on previously evaluated cases. No microdata output.
python paired_prices.py [ability.csv DataExpo2018.zip]
"""
from fractions import Fraction as F
from itertools import product
import sys
import item_tasks as items
from item_tasks import np
import weather_panel as wx
from weather_test import areas


def pair(x, m):
    if m:
        return max(x, 0), max(-x, 0), F(1, 2)-max(-x, 0), F(1, 2)-max(x, 0)
    a, b = F(1, 4)+x/2, F(1, 4)-x/2
    return a, b, a, b


def distribution(u, z, m1, m2):
    # u=sqrt(g), z indexes the hard family. m_i is the matching probability.
    ans = [F() for _ in range(16)]
    b = (1+z)*u
    rho = 1/(1+z)
    for x, p in [(F(), 1-rho), (b, rho/2), (-b, rho/2)]:
        M, S = pair(x, True), pair(x, False)
        left, right = [[t*m+(1-t)*s for m, s in zip(M, S)] for t in (m1, m2)]
        for i, j in product(range(4), repeat=2):
            ans[4*i+j] += p*left[i]*right[j]
    assert sum(ans) == 1 and min(ans) >= 0
    assert (ans[0]+ans[5]-ans[1]-ans[4])/2 == (1+z)*u*u/2
    return ans


def divergence(u, m1, m2):
    P = distribution(u, F(), m1, m2)
    Q = distribution(u, F(1, 2), m1, m2)
    assert all(sum(P[i:i+4]) == sum(Q[i:i+4]) for i in range(0, 16, 4))
    assert all(sum(P[i::4]) == sum(Q[i::4]) for i in range(4))
    assert all(p or q == 0 for p, q in zip(P, Q))
    return sum((q-p)**2/p for p, q in zip(P, Q) if p)


def algebra():
    for level in range(3, 11):
        u = F(1, 2**level)
        a, b, c = [divergence(u, F(x), F(y)) for x, y in [(0, 0), (1, 0), (1, 1)]]
        y = a/4 + b/2 + c/4
        n = divergence(u, F(1, 2), F(1, 2))
        assert y >= n
        print("sqrt g, normalized chi-square", float(u),
              np.round([float(z) for z in (a/u**4, b/u**3, c/u**2, y/u**2, n/u**4)], 6))


def grid(a, b, v, second, L):
    # First lattice point in the interval is min(a,b)+r/L,
    # where r is uniform on [0,1). Split according to the point count.
    p, length = np.minimum(a, b), np.abs(a-b)
    n = np.floor(length*L)
    fraction = length*L-n
    first, sq = 0., 0.
    for low, high, count in [(0., fraction, n+1), (fraction, 1., n)]:
        weight = high-low
        avg = p+(low+high+count-1)/(2*L)
        first += np.mean(weight*count*np.sign(a-b)*(v-avg)/L)
        sq += np.mean(weight*(count/L)**2*(second-2*avg*v+avg**2+(weight/L)**2/12))
    return first, sq, np.minimum(1., L*length).mean()


def assess(name, a, b, v, second, fee=1.):
    # In original units, settled gross benefit has conditional moments v and second.
    # Gross benefits here may lie outside the price menu. Clip prices only.
    a, b = np.clip(a/fee, 0, 1), np.clip(b/fee, 0, 1)
    v, second = v/fee, second/fee**2
    x, mid = a-b, (a+b)/2
    assert np.min(second-v**2) > -1e-9
    actual = np.mean(x*(v-mid))
    proxy = np.mean(x**2)/2
    error = np.mean(x*(a-v))
    assert abs(actual-proxy+error) < 1e-10
    M, S = abs(x), a+b-2*a*b
    moments = [np.mean(S*S)/4, np.mean(S*M)/4, np.mean(M*M)/4]
    assert abs(moments[-1]-proxy/2) < 1e-12
    # D times a realized net margin, integrated under the shared quote.
    second_pay = np.mean(M*(second-2*mid*v+mid**2+x**2/12))
    # If the observer knows both thresholds and can sample any job directly.
    second_direct = np.mean(x**2*(second-2*mid*v+mid**2))
    profit = lambda y: np.mean(y*(v-y/2))
    assert abs(actual-profit(a)+profit(b)) < 1e-12
    vals = [proxy, actual, M.mean(),
            *(np.sqrt(max(0., w-proxy**2)) for w in moments),
            *(np.sqrt(max(0., w-actual**2)) for w in [second_pay, second_direct])]
    for L in (1, 4, 8, 15, 31, 63, 255):
        first, sq, request = grid(a, b, v, second, L)
        assert abs(actual-first) < 1e-11 and sq >= second_direct-1e-11
        assert L != 1 or abs(sq-second_pay) < 1e-11
        if L in (4, 15, 255):
            vals.extend([np.sqrt(max(0., sq-actual**2)), request/fee])
    if name in ("items 16 prices trained", "weather 4 trained"):
        goal = .05 if name.startswith("items") else .5
        for L in [1, 4, 15, 255, 0]:
            if L:
                _, second_w, request = grid(a, b, v, second, L)
            else:
                second_w, request = second_direct, 1.
            jobs = int(np.ceil((second_w-actual**2)*(1000*fee/goal)**2))
            print("PLAN", name, L, jobs, round(request*jobs), "max interval", M.max())
    # SD * 1000 / sqrt(1 million) is numerically SD per observation.
    print(name, "proxy, gain, disagreement/1000", np.round(
          np.array(vals[:3])*[1000*fee, 1000*fee, 1000], 6),
          "SE per 1000 at 1M [0,1,2 matched, one fee outcome, direct, then (SE, fraction) for L=4,15,255]", np.round(np.array(vals[3:])*fee, 6))


def item_study(csv):
    train, test, ref, _ = items.data(csv)
    testK = items.empirical(test)
    rand = np.random.default_rng(192)
    # The settlement .5-sigma*H*Y uses an exactly known quality of .5.
    # H=0 on a tie. Y on a target tie has magnitude 1 after randomization.
    avg = test.mean(0)
    var = (2*avg*(1-avg))[:, None] - testK**2
    mask = items.OFF
    for c in (16, 2):
        _, fits, methods, _ = items.analyze(items.difference(train), testK, ref, c, rand)
        pooled = items.pooled(testK, methods["pool"])
        for key in ["prices", "direct", "families", "pairs"]:
            ideal = items.pooled(testK, methods[key])
            for kind, a, b in [("trained", fits[key], fits["pool"]),
                               ("reprice", ideal, pooled)]:
                v = .5-testK
                assess(f"items {c} {key} {kind}", (.5-a)[mask], (.5-b)[mask],
                       v[mask], (var+v**2)[mask])


    # Compare all original masks. The single illustrative mask above instead
    # applies b=2 immediately after b=16, with no intervening b=8 draws.
    rand = np.random.default_rng(192)
    d = items.difference(train)
    items.link(d, 16, rand)
    for c in (8, 2):
        metrics = []
        for _ in range(12):
            _, f, _, _ = items.analyze(d, testK, ref, c, rand)
            a = f["prices"]
            b = f["pool"]
            proxy = 500*np.mean((a-b)[mask]**2)
            gain = items.cost(b, testK)-items.cost(a, testK)
            metrics.append((proxy, gain))
        rows = np.array(metrics)
        print("ALL", c, "proxy gain (per thousand) mean, min, max, positive count",
              rows.mean(0), rows.min(0), rows.max(0), (rows>0).sum(0), flush=True)


def weather_study(path):
    panel = wx.load(path)
    for lead in (4, 2):
        data = [[], [], [], []]
        for _, train, test in wx.groups(panel, lead):
            _, _, d, h = wx.scores(train)
            _, _, _, val = wx.scores(test)
            for col, row in zip(data, [h.mean(0), areas(abs(d).mean(0))[1],
                                       val.mean(0), (val**2).mean(0)]):
                col.append(row)
        full, direction, means, seconds = map(np.array, data)
        print("weather test price outside [0,4]", ((means<0) | (means>4)).mean())
        for kind, values in [("trained", full), ("revision", direction), ("reprice", means)]:
            assess(f"weather {lead} {kind}", values, values.mean(0), means, seconds, 4)


if __name__ == "__main__":
    algebra()
    files = (None, None) if len(sys.argv) == 1 else sys.argv[1:]
    item_study(files[0])
    weather_study(files[1])
