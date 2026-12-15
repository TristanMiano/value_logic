"""Tests of the review calculation, with no fitting on the test data."""
import numpy as np

from market import W, inputs, rng, at, rates, target, ideal
from merge import groups_from_planes, read


def discover(fit):
    return groups_from_planes(fit, task=fit.spec.task, radius=.16, threshold=.5)


def gate(fit, v, g):
    """One activation bit per role, oriented by the physical price input."""
    mask = g.sum(0) > 0
    j = (np.linalg.norm(fit.jumps, axis=1)[:, None] * g).argmax(axis=0)
    active = fit.hidden(v)[:, j] > 0
    return (active == (fit.d[j] < 0)) & mask


def loss(bits, x, price):
    return np.maximum(x - price, 0.) - bits * (x - price)


def rms(a):
    return np.sqrt(np.mean(a**2))


def report_actions(fit, v, J, g):
    """A direct actor repeats its action. Missing gate assignments decline."""
    s = fit.spec
    if s.task == "direct":
        # Use its actual unconditional decision for each verdict.
        return np.repeat(gate(fit, v, g[:, :1]), 3, axis=1)
    return gate(fit, v, g[:, :3])


def mirrors(seed, n):
    v = at(inputs(seed, 41, n, True), .5)
    opposite = v.copy()
    opposite[:, :3] *= -1
    return v, opposite


def collision(a, b, x, tick):
    """Oracle sees pair identity. A collision makes both orientations possible."""
    same = (np.rint(a/tick) == np.rint(b/tick)).all(1)
    return same.mean(), (same[:, None] * np.abs(x - .5)).mean()/2


def mirror_test(fit, J, g, n=2048):
    v, alt = mirrors(fit.spec.seed, n)
    both = np.vstack([v, alt])
    x = rates(both)
    regret = loss(report_actions(fit, both, J, g), x, .5)
    y = fit.predict(both)
    out = {"mirror_job": regret.mean(), "mirror_reference": abs(x-.5).mean()/2}
    for tick in (.001, .005, .02):
        match, floor = collision(y[:n], y[n:], x[:n], tick)
        out[f"match_{tick}"] = match
        out[f"floor_{tick}"] = floor
    out["gap"] = out["floor_0.005"] - out["mirror_job"]
    return out


def market_test(fit, J, g, held=True, n=4096):
    spec = fit.spec
    v = inputs(spec.seed, 43 + int(held), n, held)
    x = rates(v)
    k = .5 + .5 * v[:, 3:4]
    original = target(v, spec.w, spec.task)
    quote = fit.predict(v)
    out = {"rms": rms(quote-original), "old_regret": .5*((quote.clip(0, 1)-original)**2).mean(),
           "role_fraction": (g.sum(0)>0).mean(),
           "path_cost": np.linalg.norm(fit.jumps, axis=1).sum()}
    acts = gate(fit, v, g)
    cond = report_actions(fit, v, J, g)
    out["report_acc"] = (cond == (x>k)).mean()
    out["job"] = loss(cond, x, k).mean()
    out["decline"] = loss(np.zeros_like(cond), x, k).mean()
    out["prior"] = loss(k < .5, x, k).mean()
    if spec.task != "gross":
        mean = x @ spec.w.T
        nb = len(J)-3 if spec.task == "review" else len(J)
        out["baseline"] = loss(acts[:, -nb:], mean, k).mean()
    if spec.task != "direct":
        y = read(fit, v, J, g)[0][:, :3]
        out["read"] = ((y-x)**2).mean()/2
        out["rank"] = (x.max(1) - x[np.arange(n), y.argmax(1)]).mean()
    if held:
        cap = abs(v[:, 0]-v[:, 1]+v[:, 2]) > 2.
        for name, use in [("cap", cap), ("inside", ~cap)]:
            out["rms_"+name] = rms((quote-original)[use])
            out["job_"+name] = loss(cond, x, k)[use].mean()
    return out


def replaced(fit, a, b, g):
    """All single-block contributions at once, using actual output weights."""
    return np.einsum("nj,ji,jl->nil", fit.hidden(b)-fit.hidden(a), g, fit.a)


def single_change(fit, J, g, n=2046):
    """Change exactly one report rate, leaving price and nuisance fixed."""
    assert fit.spec.task == "review" and n%3 == 0
    w = fit.spec.w
    new = inputs(fit.spec.seed, 45, n, True)
    old = new.copy()
    old[np.arange(n), np.arange(n) % 3] *= -1
    k = .5 + .5 * old[:, 3:4]
    x, y = rates(old), rates(new)
    base_rows = w[:len(J)-3]
    X, Y = np.column_stack([x, x @ base_rows.T]), np.column_stack([y, y @ base_rows.T])
    L = g.T @ (fit.jumps * (fit.d < 0)[:, None])
    price_part = (k-Y).clip(min=0.) - (k-X).clip(min=0.)
    prediction = J * price_part[:, :, None] + L * (Y-X)[:, :, None]
    actual = replaced(fit, old, new, g)
    contrast = replaced(fit, at(old, 1.), at(new, 1.), g) - replaced(fit, at(old, 0.), at(new, 0.), g)
    ideal_delta = -(Y-X)[:, :, None] * J
    original = target(old, w)
    expected = target(new, w)
    after_report = fit.predict(old) + actual[:, :3].sum(1)
    after_both = after_report + actual[:, 3:].sum(1)
    # Exchange the labels only. The tested perturbations themselves are unchanged.
    wrong = contrast.copy()
    wrong[:, :3] = np.roll(wrong[:, :3], 1, axis=1)
    return {"single_rms": rms(actual-prediction),
            "single_relative": rms(actual-prediction)/rms(ideal_delta),
            "response": rms(actual),
            "contrast": rms(contrast-ideal_delta)/rms(ideal_delta),
            "wrong_names": rms(wrong-ideal_delta)/rms(ideal_delta),
            "off_target": rms(actual[:, :3][x==y]),
            "before": rms(original-expected),
            "report_only": rms(after_report-expected),
            "with_baseline": rms(after_both-expected),
            "lawful": rms(fit.predict(new)-expected)}


def paired(seed, n=256):
    """Two decisions per fixed baseline, original and mirror, each toggle.

    Values below are centered probabilities in [-.42,.42]. A/B index the
    agreement and disagreement members; a single sign is toggled. All targets
    occupy the held-out orthants. Both baselines and all nuisances are fixed
    within each pair. The donors and recipient occupy training orthants.
    """
    z = rng(seed, 46)
    x = z.uniform(.13, .245, (3, n, 3))
    x[:, :, 1] = z.uniform(-.09, -.04, (3, n))
    for i in (0, 2):
        x[i, :, i] = z.uniform(.19, .24, n)
        x[i, :, 2-i] = z.uniform(.035, .055, n)
    u = z.uniform(.12, .15, (3, n, 1))
    d = np.array([1., -17/8, 1.])
    y = x + u*d
    k = np.stack([((x[i, :, i]+y[i, :, i])/2) for i in range(3)])
    k += z.uniform(-.005, .005, k.shape)
    base = x - .1*d
    signs = np.array([1., -1.])[None, None, :, None, None]
    dest = (np.stack([x, y], 2)[:, :, None, :, :]*signs).reshape(-1, 3)
    start = (np.repeat(base[:, :, None, None, :], 2, 3)*signs).reshape(-1, 3)
    price = (np.repeat(k[:, :, None, None, None], 2, 3)*signs).reshape(-1, 1)
    nuisance = z.uniform(-1, 1, (3*n, 2)).repeat(4, axis=0)
    old = np.column_stack([start/.42, price/.5, nuisance])
    new = np.column_stack([dest/.42, price/.5, nuisance])
    # Each donor supplies exactly one coordinate. Other rates are the same
    # within the A/B pair and are sampled conditional on the training support.
    donors = []
    for i in range(3):
        src = inputs(seed, 47+i, 3*n).repeat(4, axis=0)
        src[:, :3] *= np.sign(src[:, i]*new[:, i])[:, None]
        src[:, i] = new[:, i]
        src[:, 3:] = old[:, 3:]
        donors.append(src)
    if __debug__:
        assert (abs(dest-price)>.05-1e-10).all()
        assert np.max(abs((dest-start) @ W.T)) < 1e-12
        def hold(v):
            a, b, c = (v[:, :3]>0).T
            return (a == c) & (b != c)
        for s in [old, new, *donors]:
            assert abs(s).max() <= 1. and (hold(s) == (s is new)).all()
        bits = dest > price
        assert (bits[::2] == bits[::2, :1]).all()
        assert ((bits[1::2] != bits[::2]).sum(1)==1).all()
        for i in range(3):
            assert np.array_equal(donors[i][:, i], new[:, i])
    return old, new, donors


def packet(fit, old, donors, g):
    base = fit.hidden(old)
    hidden = base.copy()
    for i, donor in enumerate(donors):
        mask = g[:, i] > .5
        hidden[:, mask] = fit.hidden(donor)[:, mask]
    return hidden @ fit.a + fit.intercept


def graft(fit, g, n=256):
    """Use report blocks in the existing trained price head without retraining."""
    w = fit.spec.w
    old, new, donors = paired(fit.spec.seed, n)
    gold = target(new, w)
    fee = .002
    desired = gold > fee
    assert not desired[::2].any() and desired[1::2].all()
    raw = packet(fit, old, donors, g)
    ref = packet(fit, at(old, 0.), [at(d, 0.) for d in donors], g)
    corrected = raw - ref
    clean = fit.predict(new)
    untouched = fit.predict(old)

    def score(y):
        return ((y > fee) == desired).mean()

    def regret(y):
        return (np.abs(gold-fee) * ((y > fee) != desired)).mean()

    # Preserve the sizes of the changed groups. Permute memberships only.
    random_g = rng(fit.spec.seed, 50).permutation(g, axis=0)
    random_out = packet(fit, old, donors, random_g)
    zero = at(old, 0.)
    random_out -= packet(fit, zero, [at(d, 0.) for d in donors], random_g)
    # Equal heads and unchanged total intervention distribution. Reassign the
    # realized effects to the opposite member of the same recipient pair.
    other = np.arange(len(new)) ^ 1
    matched = corrected[other]
    out = {"recipient": score(untouched), "raw": score(raw),
           "ref": score(corrected), "clean": score(clean), "random": score(random_out),
           "other": score(matched), "raw_error": rms(raw-gold), "ref_error": rms(corrected-gold),
           "clean_error": rms(clean-gold), "ref_level": rms(ref),
           "raw_loss": regret(raw), "ref_loss": regret(corrected),
           "clean_loss": regret(clean), "random_loss": regret(random_out),
           "recipient_loss": regret(untouched),
           "best_donor": max(score(fit.predict(v)) for v in donors),
           "always_buy_loss": regret(np.ones_like(raw)),
           "price": gold[1::2].mean()}
    assert abs(out["recipient"]-.5) < 1e-10
    for i in range(3):
        out["toggle"+str(i+1)] = score_per_toggle(corrected, desired, fee, i, n)
    return out


def score_per_toggle(y, desired, fee, i, n):
    rows = slice(4*n*i, 4*n*(i+1))
    return ((y[rows] > fee) == desired[rows]).mean()


def check(spec):
    f = ideal(spec)
    J, g = discover(f)
    assert np.all(g.sum(0)>=1) and (g.sum(1)==1).all()
    assert mirror_test(f,J,g)["mirror_job"] < 1e-13
    for held in (False, True):
        assert market_test(f,J,g,held)["job"] < 1e-13
    assert single_change(f,J,g)["contrast"] < 1e-10
    assert graft(f,g)["ref_error"] < 1e-13


if __name__ == "__main__":
    from market import Spec
    for clients in ("one","both","dup"):
        check(Spec(173, clients))
    print("Exact solution passed")
