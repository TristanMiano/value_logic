"""P7-C012, Codex (GPT-6). Reconstruct the 26 office contrasts from watch cards and random draws.

Separate implementation after inspecting the locked specification and code. No imports of office/watch code.
Run from here with python -B verify.py DIR containing watch4.npz ... watch31.npz.
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.stats import t

OFFICE = Path(__file__).resolve().parents[1]
F = 2.25
GEAR = np.array([(1, 1), (.75, 1), (.35, 1), (1, .4),
                 (.60, .60), (.95, .88), (.85, .4), (.86, .96)])
# Terms used by each competing pricing rule, excluding regular and covered.
OTHER = [1, 2, 4, 5, 6, 7, 8]
FEES = np.array([.006, .0025, .006])
PACKAGES = [(0, 3), (0, 4), (0, 0), (0, 1), (1, 3), (1, 4), (1, 0), (1, 1)]


def values(records, main="early_work"):
    """Compute posted differences, independently check the salary labels."""
    pay = records["pay"]
    profiles = np.empty((len(pay), 9, 3))
    for k, coins in enumerate(pay):
        lo = 1 + np.argmin(coins)
        hi = 3-lo
        task = [(0, 3, 0), (0, 3, hi), (0, 3, lo), (0, 3, 3),
                (0, 0, 0), (0, lo, 0), (1, 3, hi), (1+lo, 3, 0), (4, 3, 3)]
        for a, name in enumerate((main, "open_work")):
            rec = records[name][k]
            profiles[k, :, a] = [rec[j, 1, x]-rec[j, 0, y] for j, x, y in task]
        m, M = np.sort(coins)
        profiles[k, :, 2] = [m+M, m, M, 0., 0., m, M, m, 0.]
    return profiles.reshape(-1, 3)


def forecast(v, rng, n):
    """Regress graded realized payoffs and extrapolate separately to each machine."""
    dims = (len(v), n)
    p = rng.uniform(.12, 1., dims)
    rate = rng.uniform(0., F, dims)
    success = rng.random(dims) < p
    p2 = p*p
    a = p2.sum(1)[:, None]
    b = (p*p2).sum(1)[:, None]
    c = (p2*p2).sum(1)[:, None]
    def earn(w):
        buy = rate < p*v[:, w:w+1]
        def moment(x):
            h = x*buy
            return v*((h*success).sum(1)[:, None]) - (h*rate).sum(1)[:, None]
        u, z = moment(p), moment(p2)
        det = a*c-b*b
        lin = (c*u-b*z)/det
        quad = (a*z-b*u)/det
        return (lin[..., None]+quad[..., None]*GEAR[:, w])*GEAR[:, w]
    return earn(0)-earn(1)


def calendars(v, rng, n):
    """Realized performance, including payment on unsuccessful attempts."""
    s = np.empty((len(v), 2, len(GEAR)))
    cost = np.empty_like(s)
    for k, gear in enumerate(GEAR):
        f = rng.uniform(0., F, (len(v), n))
        noise = rng.random((len(v), n))
        for j, p in enumerate(gear):
            buy = f < p*v[:, j:j+1]
            s[:, j, k] = (buy & (noise < p)).mean(1)
            cost[:, j, k] = (buy*f).mean(1)
    return s, cost


def exact(v):
    cut = (v[:, :2, None]*GEAR.T).clip(0., F)
    return cut*GEAR.T/F, .5*cut**2/F


def score(v, data):
    s, cost = data
    return v[:, :, None, None]*s[:, None] - cost[:, None]


def gain(scores):
    return scores[:, :, 0]-scores[:, :, 1]


def active(bids, action):
    h, c = bids[:, :, 0], bids[:, :, 1]
    terms = [np.where(sel[:, None], h, c).mean(2) for sel in action.transpose(1, 0, 2)]
    return np.stack([*terms, h.mean(2), c.mean(2)], 2)


def quotes(r):
    return np.stack([r[:, 0, 0]-r[:, 0, 1],
                     r[:, 0, 0]-np.max(r[:, 0, 3:], 1),
                     r[:, 2, 1]-r[:, 2, 0]], 1)


def choose(now, future, cost=.004, weather=2):
    current = now[::9, :, :, weather].repeat(9, axis=0)
    packages = []
    for worker, policy in PACKAGES:
        price = .035*worker
        if policy < 2:
            price += .0025 + cost*(worker != policy)
        packages.append(current[:, :, worker]+future[:, :, policy]-price)
    return np.stack(packages, 2)


def other(z):
    return z.reshape(-1, 9, *z.shape[1:])[:, OTHER]


def rival(v, rule):
    cash = v[:, 2]
    premium = np.round(v[3::9, 0], 2)
    order = np.arange(len(v)) % 9
    pay = np.isin(order, (1, 2, 3, 4, 6, 8))
    offset = np.repeat(premium, 9)
    if rule == "fixed":
        excess = 0.
    elif rule == "taste":
        excess = offset
    elif rule == "paired":
        excess = offset*pay
    elif rule == "common":
        excess = premium.mean()*pay
    elif rule == "both":
        residual = np.round(v[::9, 0]-1.7, 2).repeat(9)
        excess = np.where(pay, offset, residual)
    else:
        raise ValueError(rule)
    return np.stack([cash+excess, cash, cash], 1)


def metrics(v, est, rule):
    x = rival(v, rule)
    g = score(x, exact(x))
    predicted = quotes(active(g, gain(g)>0.))
    p, b = other(predicted), other(est)
    costs = np.array([.1, .45, .95, 1.6])
    h, y = other(x)[:, :, :1], other(v)[:, :, :1]
    return dict(mae=abs(p-b).mean(), accuracy=((p > FEES)==(b > FEES)).mean(),
                sale=((h>costs)==(y>costs)).mean(), error=abs(h-y).mean())


def neutral(v, i):
    weak = v[1::9]
    def seed(k):
        return np.random.default_rng([59115, i, k])
    choose_h = forecast(weak, seed(0), 8192)[:, 0] > 0
    def contrast(days):
        def trial(k):
            g = score(weak, calendars(weak, seed(k), days))
            return np.where(choose_h, g[:, 0, 0], g[:, 0, 1]).mean(1)
        return trial(1)-trial(2)
    small, long = contrast(12), contrast(2048)
    return (np.mean(small>.006)-np.mean(long>.006),
            np.mean(long+.01>.006)-np.mean(long>.006))


def reenact(v, i, n=8192, days=2048):
    def seed(k):
        return np.random.default_rng([27441+i, k])
    fit = forecast(v, seed(921), n)
    past = calendars(v, seed(1931), days)
    sim = score(v, past)
    forecast_surplus = active(sim, fit>0)
    estimated = choose(sim, forecast_surplus)
    return fit, sim, forecast_surplus, estimated


def registered(cards, i):
    v = values(cards)
    fit, sim, b, hires = reenact(v, i)
    decision = hires.argmax(2)
    rev = quotes(b)
    H, C, M = range(3)
    low, high, cov = [slice(j, None, 9) for j in (1, 2, 3)]
    actual = score(v, exact(v))
    y = active(actual, fit>0.)
    pred = quotes(y)
    gross = choose(actual, y)
    neutral_one, neutral_two = neutral(v, i)
    f, m = decision[low, H], decision[low, M]
    original = fit[low, H]
    more = exact(v)[0][low, 0, 1] > exact(v)[0][low, 1, 1]
    dimmer = more & (original[:, 1]<-.003) & (gain(actual)[low, H, 1]<-.003)
    covered = ((rev[cov, 0]>.006) & (rev[cov, 2]>.006) &
               (fit[cov, H]>0).all(1) & (fit[cov, C]<=0).all(1))
    split = (f==6)
    short_fit, _, short_b, _ = reenact(v, i, 128, 12)
    short_y = active(actual, short_fit>0.)
    short = abs(quotes(short_b)-quotes(short_y)).mean()
    alternate = {}
    for name in ("early_two", "lamp_two", "deep_work", "absolute_work"):
        x = values(cards, name)
        _, _, alt_order, alt = reenact(x, i)
        a, z = quotes(alt_order), alt.argmax(2)
        alternate[name] = ((z[low, H]==6).mean(),
                           {rule: metrics(x, a, rule) for rule in ("taste","paired","both")})
    paid = alternate["lamp_two"][1]
    rules = {r:metrics(v, rev, r) for r in ("fixed","taste","common","paired")}
    def gap(name):
        pair = alternate[name][1]
        return pair["taste"]["mae"]-pair["paired"]["mae"]
    data = dict(
        dimmer=dimmer.mean(),
        responsive=((original[:, 0]>.003) & (original[:, 2]<-.003)).mean(),
        opposing=((rev[low, 0]>.006) & (rev[low, 2]>.006)).mean(),
        different_authority=(split & (m>=4) & (m!=6)).mean(),
        protected_free=(choose(sim,b,0.).argmax(2)[low, H]==6).mean(),
        exercised=(split & (original>0).any(1) & (original<=0).any(1)).mean(),
        cost=(split & (choose(sim,b,.08).argmax(2)[low, H]!=6)).mean(),
        refusal=((f>=4) & (choose(sim,b,weather=0).argmax(2)[low, H]<4) &
                 (choose(sim,b,weather=3).argmax(2)[low, H]<4)).mean(),
        lock=((rev[cov, 0]>.006) & (rev[cov, 1]<.0025) & (decision[cov,H]==4)).mean(),
        opposed_review=covered.mean(),
        high_divide=((decision[high,H]==6) & (decision[high,M]==7)).mean(),
        option=pred[low,1].mean(),
        advance_prediction=((other(rev)>FEES)==(other(pred)>FEES)).mean(),
        precision=rules["paired"]["accuracy"],
        over_taste=rules["taste"]["mae"]-rules["paired"]["mae"],
        over_wage=rules["fixed"]["mae"]-rules["paired"]["mae"],
        over_mean=rules["common"]["mae"]-rules["paired"]["mae"],
        over_unconditional=rules["paired"]["sale"]-rules["taste"]["sale"],
        calibration=split.mean()-alternate["early_two"][0],
        plant_flip=paid["paired"]["error"]-paid["taste"]["error"],
        two_quotes=paid["taste"]["error"]-paid["both"]["error"],
        depth=gap("deep_work"), encoding=gap("absolute_work"),
        experience=short-abs(pred-rev).mean(),
        false_power=neutral_one, true_power=neutral_two)
    stats = alternatives(v, sim, actual, fit, decision, hires)
    return data, stats | supplemental(v, decision, fit, y, pred, rev, gross, covered, dimmer, low, cov)


def supplemental(v, decision, fit, y, pred, rev, gross, covered, dimmer, low, cov):
    # Separate a claim about C's own grades from a cash grade of C's policy.
    nz = (fit[cov,1]<0).all(1)
    go = fit>0.
    s, k = exact(v)
    ss = active(s[:, None], go)[:,0]
    for owner in (1,2):
        claim = y[:,owner,1]-y[:,owner,0]
        delta = v[:,0]-v[:,owner]
        err = abs(pred[:,0]+claim-delta*(ss[:,0]-ss[:,1]))
        assert np.max(err)<1e-12
    index = np.arange(len(v))
    h, m = decision[:,0], decision[:,2]
    def diff(a):
        return a[index,h]-a[index,m]
    h_change = diff(gross[:,0])
    money_change = -diff(gross[:,2])
    success = diff(ss[:,[3,4,0,1,3,4,0,1]])
    same = (h[low]==6) & (m[low]>=4) & (m[low]!=6)
    # Both contracts install C today. All of the difference in success
    # comes from tomorrow's appointment. Costs cancel in the price sum.
    delta = v[low,0]-v[low,2]
    assert np.allclose((h_change+money_change)[low][same], (delta*success[low])[same],
                       atol=1e-12, rtol=0)
    assert (success[low][same]>0).all()
    gap = s[low,0,1]-s[low,1,1]
    gross_day = score(v,(s,k))
    gain_day = -gain(gross_day)[low,0,1]
    return dict(
        cov=covered.sum(),
        stricter=(covered & nz).sum(),
        support_C=(covered & (y[cov,1,1]-y[cov,1,0]>.006)).sum(),
        actual_opp=(covered & (pred[cov,0]>.006) & (pred[cov,2]>.006)).sum(),
        cov_positive=(covered & (v[cov,1]>0)).sum(),
        cov_both_exact=(covered & (gain(gross_day)[cov,0]>0).all(1)
                         & (gain(gross_day)[cov,1]<0).all(1)).sum(),
        low=same.sum(),
        bind_H=(same & (m[low]==4)).sum(),
        bind_C=(same & (m[low]==5)).sum(),
        forecast_C=(same & (m[low]==7)).sum(),
        h_gain=h_change[low][same].sum(),
        cash_loss=money_change[low][same].sum(),
        more_light=success[low][same].sum(),
        h_loses=(same & (h_change[low]<=0)).sum(),
        cash_wins=(same & (money_change[low]<=0)).sum(),
        dimmer=dimmer.sum(),
        gain=gain_day[dimmer].sum(),
        forgo=gap[dimmer].sum(),
        all_open=((v[low,1]>0)&(v[low,0]>v[low,1])&(v[low,0]<F)).sum(),
        support=(pred[low,0]>.006).sum(),
        switched=((pred[low,0]>.006) & (pred[low,2]>.006)).sum(),
        fitted=((rev[low,0]>.006) & (rev[low,2]>.006)).sum(),
        )


def alternatives(v, sim, actual, fits, decision, quoted):
    """Exploratory. Add an anonymous instruction on the low-value need.

    Today's hire is C. A weather service automatically calls the chosen worker
    tomorrow. Compare to the original optimum estimated from the same history.
    """
    use = slice(1, None, 9)
    h = decision[use, 0]
    cash = decision[use, 2]
    focus = (h == 6) & (cash >= 4) & (cash != 6)
    chosen = fits[use, 0] > 0
    reference = quoted[use, 0, 6]  # C today, H decides tomorrow
    cost_today = sim[::9, 0, 1, 2]-.035
    fee = .0065
    old_expected = active(actual, fits>0.)[use, 0, 0]
    assert np.allclose(reference, cost_today + active(sim, fits>0.)[use, 0, 0] - fee)
    p, q = GEAR.T
    posted = v[use, 2, None]
    proxy = posted + v[3::9, 0, None].round(2)
    assert ((proxy[focus] > posted[focus]) & (proxy[focus] < F)).all()
    auc = np.stack([proxy[:, 0], posted[:, 0], posted[:, 0]], 1)
    tuned = gain(score(auc, exact(auc)))[:, 0] > 0
    n = len(h)
    options = {"parity": np.tile(p>=q, (n, 1)),
               "ratio": np.tile(3*p*p>2*q*q, (n, 1)),
               "one_bid": tuned}
    out = {}
    for key, select in options.items():
        def order_pay(s):
            return np.where(select, s[use, 0, 0], s[use, 0, 1]).mean(1)
        change = order_pay(actual)-old_expected
        gain_quote = order_pay(sim)+cost_today-fee-reference
        equal = (select==chosen).all(1)
        assert (abs(gain_quote[equal])<1e-12).all()
        def total(field, values):
            out[key+"_"+field] = values[focus].sum()
        total("agreement", equal)
        total("points", (select==chosen).sum(1))
        total("prefer", gain_quote>1e-12)
        total("tie", abs(gain_quote)<=1e-12)
        total("if_lower_cost", gain_quote+.004>1e-12)
        total("strict_cost", change+.004>1e-12)
        total("gap", change)
        total("gap_abs", abs(change))
    # Additional law, independent uniform success chances. Compare to the
    # agent that knows the true weather-specific H surplus, not its estimate.
    h = v[use, 0]
    c = v[use, 1]
    ok = focus & (c>0.) & (c<h) & (h<F)
    out["interior"] = ok.sum()
    h, c = h[ok], c[ok]
    t = np.sqrt(2*c/h-(c/h)**2)
    # Direct integral check over the disagreement wedge. Three-node quadrature
    # in each direction integrates the resulting degree-three terms exactly.
    nodes, weights = np.polynomial.legendre.leggauss(3)
    for label, u in (("threshold", np.sqrt(2/3)), ("par", 1.),
                     ("price", np.sqrt(2*posted[ok,0]/proxy[ok,0]-(posted[ok,0]/proxy[ok,0])**2))):
        loss = h*h*(u-t)**2*(u+2*t)/(24*F)
        worst = h*h*abs(u*u-t*t)/(2*F)
        numerical = 0.
        for x, wx in zip(nodes, weights):
            pC = (1+x)/2
            qC = pC*c
            for z, wz in zip(nodes, weights):
                pH = pC*((u+t)+(u-t)*z)/2
                qH = pH*h
                value_gap = h*(pH*qH-pC*qC)/F - (qH*qH-qC*qC)/(2*F)
                numerical += wx*wz*pC*abs(u-t)*abs(value_gap)/4
        assert np.allclose(numerical,loss,atol=1e-12,rtol=0)
        out[label+"_mistake_uniform"] = (abs(u-t)/2).sum()
        out[label+"_loss_uniform"] = loss.sum()
        out[label+"_loss_sup"] = worst.sum()
        out[label+"_over_uniform"] = (loss>.004).sum()
        out[label+"_over_sup"] = (worst>.004).sum()
    # Stress the shared cutoff around a weather boundary. At p_C=1 each
    # fitted H-minus-C review score is quadratic in p_H. Evaluate the *same*
    # learned reviewers there by interpolation of their first three forecasts.
    x = GEAR[:3, 0]
    u = np.sqrt(2/3)
    tariff = v[use, 0]
    sub = v[use, 1]
    assert np.all((tariff[focus]>sub[focus]) & (sub[focus]>0) & (tariff[focus]<F))
    for label, z, partner in [("below", u-.001, 2), ("above", u+.001, 3)]:
        wts = np.linalg.solve(np.vander(x, 3).T, [z*z, z, 1.])
        votes = (fits[use, :, :3]@wts) > 0
        alive = (tariff**2*z*z - sub*(2*tariff-sub))/(2*F)
        opt_loss = np.where(z > u, np.maximum(-alive, 0), np.maximum(alive, 0))
        learned = (votes[:,0].astype(float) - float(z>u))*alive
        out[label+"_opt"] = opt_loss[focus].sum()
        out[label+"_learned"] = learned[focus].sum()
        out[label+"_learned_wins"] = (learned[focus]>.004).sum()
        # Mix the stress shift 3:1 with an ordinary state in which the automatic
        # rule calls the same worker. Test against the original binding offers.
        other_state = gain(actual)[use,0,partner]
        w = fits[use,:,partner]>0.
        def worth(first, second):
            return .75*first*alive+.25*second*other_state
        h_grade = worth(votes[:,0],w[:,0])-.0065
        c_grade = worth(votes[:,1],w[:,1])-.0025
        either = np.maximum(0., worth(1.,1.))
        automatic = worth(float(z>u), options["ratio"][:,partner])-.0025
        assert np.all(automatic<either)
        rep = worth(float(z>=1.), options["parity"][:,partner])-.0025
        expected = (proxy[:,0]**2*z*z > posted[:,0]*(2*proxy[:,0]-posted[:,0]))
        bid_rule = worth(expected,tuned[:,partner])-.0025
        base = np.maximum.reduce([either, c_grade, automatic])
        more_rules = np.maximum.reduce([base, rep, bid_rule])
        out[label+"_beats"] = ((h_grade>base) & focus).sum()
        out[label+"_beats_all"] = ((h_grade>more_rules) & focus).sum()
    return out


def compare(root):
    with (OFFICE/"blocks.csv").open(encoding="utf-8") as f:
        blocks = list(csv.DictReader(f))
    with (OFFICE/"tests.csv").open(encoding="utf-8") as f:
        tests = list(csv.DictReader(f))
    assert [int(row["block"]) for row in blocks]==list(range(4,32))
    assert len(tests)==26
    checked, dist = [], []
    for row in blocks:
        i = int(row["block"])
        with np.load(root/f"watch{i}.npz") as d:
            data, aux = registered({k:d[k] for k in d.files}, i)
        assert set(data) == set(row)-{"block"}
        error = max(abs(float(row[k])-v) for k,v in data.items())
        print(i,"max difference",error,flush=True)
        if error>1e-8:
            print([(k, v, row[k]) for k,v in data.items() if abs(float(row[k])-v)>1e-8])
            raise ValueError("replay mismatch")
        checked.append(data)
        dist.append(aux)
    for row in tests:
        x = np.array([r[row["contrast"]] for r in checked])
        half = t.ppf(1-.025/26, 27)*x.std(ddof=1)/np.sqrt(28)
        for field,delta in [("low",-half),("mean",0.),("high",half)]:
            assert abs(float(row[field])-x.mean()-delta)<1e-8
        assert x.mean()-half > float(row["target"]) and int(row["pass_margin"])==1
    print("26 intervals checked")
    counts = {k: sum(x[k] for x in dist) for k in dist[0]}
    assert counts["low"] == counts["interior"] == 579
    # Counts are totals. Changes and losses are means among the selected cases.
    for k, x in counts.items():
        if isinstance(x, (float, np.floating)):
            x /= counts["dimmer"] if k in ("gain", "forgo") else counts["low"]
        print(k, x)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("root", type=Path)
    compare(p.parse_args().root)
