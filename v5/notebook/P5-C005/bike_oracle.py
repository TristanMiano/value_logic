"""Post-test matched ceilings for T273–274. P5-C005. Codex (GPT-6).

Only the search needs scipy. Proofs use the rounded proposals and rational data.
"""
import json
from pathlib import Path
import sys
from bike_proof import Q, K, RULES, TESTS, days, price, avg, variance, prove, read

FILE = Path(__file__).with_name("bike_oracle.json")


def cases(data):
    for entry in TESTS.strip().splitlines():
        size, name, label, view, lm, _ = entry.split()
        if size == '359' and view != "switch":
            key = ".".join((name, label, view))
            rule = [(Q(u), Q(v)) for u, v in RULES[size][key][1]]
            p, y = read(data, name), read(data, label)
            yield key, p, y, rule, Q(lm), price(p)[1]*Q(9, 10)
            if key == "reg.work.one":
                yield key+".low", p, y, rule, Q("1.49913"), Q(1, 200)


def search(data):
    import numpy as np
    from scipy.optimize import least_squares
    res = {}
    for key, ps, ys, rule, lm, ceiling in cases(data):
        p, y = np.array([ps, ys], dtype=float)
        n = len(rule)
        left = np.arange(n)[:, None]/n
        right = left+1/n
        mu, base = np.mean(p), float(price(ps)[0])
        mix = key.endswith('low')
        def system(x):
            u, v = x[:2*n].reshape(n, 2).T[:, :, None]
            lam, a = x[2*n], x[-1] if mix else 1.
            q = p+((y-v)**2-(y-u)**2)/lam
            q0 = np.clip(q.mean(axis=1, keepdims=True), left, right)
            q = np.clip(q, left, right)
            w = n*(a*q+(1-a)*q0-left)
            c1 = base-float(K)-np.mean(p*(right-q)+(q*q-left*left)/2, axis=1).sum()
            c0 = base-np.sum(mu*(right-q0)+(q0*q0-left*left)/2)
            r = np.r_[np.mean((y-u)*(1-w), axis=1), np.mean((y-v)*w, axis=1),
                      20*(a*c1+(1-a)*c0-float(ceiling))]
            if mix:
                r = np.r_[r, np.sum(np.mean(((y-u)**2-(y-v)**2)*(q-q0), axis=1))-lam*(c1-c0)]
            return r
        x0 = np.r_[np.array(rule, float).flatten(), float(lm)]
        if key in ("casual.level.fee","casual.peak.fee"):
            x0[7]=.89 if "peak" in key else .74
            x0[9]=np.mean(y)
            x0[-1]=11.8 if "peak" in key else 1.25
        if mix:
            x0 = [.71, .65, 1.5, .7]
        if key == "casual.level.fee":
            # Find a better starting point on the always-open branch.
            from scipy.optimize import minimize
            def objective(x):
                u, v = x[:2*n].reshape(n, 2).T[:, :, None]
                q = np.clip(p+((y-v)**2-(y-u)**2)/x[-1], left, right)
                w = n*(q-left)
                c = base-float(K)-np.mean(p*(right-q)+(q*q-left*left)/2, axis=1).sum()
                s = np.mean((y-u)**2*(1-w)+(y-v)**2*w)+x[-1]*(c-float(ceiling))
                g = np.column_stack([np.mean((u-y)*(1-w), axis=1), np.mean((v-y)*w, axis=1)])
                return 1000*s, 1000*np.r_[2*g.flatten()/n, c-float(ceiling)]
            x0 = minimize(objective, x0, method="L-BFGS-B", jac=True,
                          bounds=[(0, 1)]*(2*n)+[(.1, 5)], options={"ftol": 1e-15}).x
        fit = least_squares(system, x0, gtol=1e-14, xtol=1e-14, ftol=1e-14,
                            bounds=(0, [1.]*(2*n)+[100.]+[1.]*int(mix)))
        print(key, np.linalg.norm(fit.fun), fit.x)
        res[key] = [f"{t:.10f}" for t in fit.x]
    return res


def attack(p, y, rule, lm, target, a=Q(1), fit_mix=False):
    n = len(rule)
    base, cap = price(p)
    mu, m = avg(p), avg(y)
    c, z = base-K, base
    bins = []
    for j, (u, v) in enumerate(rule):
        l, h = Q(j, n), Q(j+1, n)
        def clip(x):
            return min(h, max(l, x))
        raw = [r+((s-v)**2-(s-u)**2)/lm for r, s in zip(p, y)]
        qb, q = clip(avg(raw)), list(map(clip, raw))
        z -= mu*(h-qb)+(qb**2-l**2)/2
        c -= avg([r*(h-x)+(x*x-l*l)/2 for r, x in zip(p, q)])
        bins.append((l, h, q, qb))
    if fit_mix:
        assert c >= target > z
        a = (target-z)/(c-z)
    net = a*c+(1-a)*z
    # Repair any undershoot by randomizing, before access, with the optimum.
    extra = (target-net)/(cap-net) if net < target else Q(0)
    assert 0 <= extra <= 1 and 0 <= a <= 1 and (1-extra)*net+extra*cap >= target
    bayes, fixed = Q(0), Q(0)
    for (l, h, q, qb), (u, v) in zip(bins, rule):
        ps = [n*((1-extra)*(a*x+(1-a)*qb)+extra*min(h, max(l, r))-l)
              for x, r in zip(q, p)]
        assert all(0 <= t <= 1 for t in ps)
        b = avg(ps)
        cov = avg([(s-m)*t for s, t in zip(y, ps)])
        bayes += cov**2/(n*b*(1-b)) if 0 < b < 1 else 0
        fixed += avg([((s-u)**2*(1-t)+(s-v)**2*t)/n for s, t in zip(y, ps)])
    return bayes/variance(y), 1-fixed/variance(y), a, extra


def certify(data, params):
    for key, p, y, rule, lm, target in cases(data):
        n = len(rule)
        frozen = prove(p, y, rule, lm, frac=target/price(p)[1])
        if key.endswith("low"):
            _, realized, a, _ = attack(p, y, rule, lm, target, fit_mix=True)
            print(key, "attack on frozen", float(realized), float(a), flush=True)
            assert frozen <= realized < frozen+Q(1, 10**6) < 0
        x = list(map(Q, params[key]))
        new = list(zip(x[:2*n:2], x[1:2*n:2]))
        bound = prove(p, y, new, x[2*n], frac=target/price(p)[1])
        top, actual, _, extra = attack(p, y, new, x[2*n], target,
                                        x[-1] if len(x) > 2*n+1 else Q(1))
        print(key, *(float(t) for t in (frozen, bound, top, top-bound, extra)), flush=True)
        assert bound <= actual <= top and frozen <= top
        assert top-bound < Q(1, 10**8)


if __name__ == "__main__":
    data = days(Path(sys.argv[1]), 2012)
    if "--fit" in sys.argv:
        print(json.dumps(search(data), indent=2))
    else:
        certify(data, json.loads(FILE.read_text()))
