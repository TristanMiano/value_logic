"""First change with a hard spending cap. P5-C001, Codex (GPT-6.3 Astra).
Enumerate probabilities through a capped binomial, then average the
future loss of a fresh one-bit learner over all possible restart times.
"""
import numpy as np
from scipy.special import bdtr
from scipy.stats import binom

from reversal_feedback import LAWS, archive, regret, update


def survival(n, cap, p, peak):
    """P(no change through j) for j=0,...,n, with cap trials."""
    if peak == 0:
        return np.ones(n + 1)
    j = np.arange(n + 1)
    # Multiply binomial probabilities for k < cap by (1 - peak)^k,
    # then absorb the remaining tail at cap.
    renorm = 1 - p * peak
    ptilde = p * (1 - peak) / renorm
    result = renorm ** j
    mask = j >= cap
    result[mask] *= bdtr(cap - 1, j[mask], ptilde)
    result[mask] += (1 - peak) ** cap * binom.sf(cap - 1, j[mask], p)
    return result


def before(alpha, peak, budget, epochs, surplus, average_gain):
    per_block = budget / epochs
    wait = [np.array([1.])]
    paid = count = 0.
    for k in range(epochs):
        n = 2 ** k
        cap = min(n, int(np.ceil((n * (2 * per_block) ** alpha) ** (1 / (1 + alpha)))))
        x = min(.5, per_block / cap)
        p = (2 * x) ** alpha
        surv = survival(n, cap, p, peak)
        prob = wait[-1][-1]
        if peak:
            draws = prob * (1 - surv[-1]) / peak
        else:
            draws = prob * sum(binom.sf(i, n, p) for i in range(cap))
        count += draws
        paid += draws * x * alpha / (alpha + 1)
        wait.append(prob * surv[1:])
        assert cap * x <= per_block + 1e-12
    waiting = np.concatenate(wait)
    first = -np.diff(waiting)
    assert paid <= budget + 1e-10 and first.min() >= -1e-10
    assert abs(peak * count - first.sum()) < 1e-9
    trial_regret = surplus * waiting[:-1].sum() + paid - count * average_gain
    return first, paid, trial_regret


def check():
    for n in range(1, 12):
        for cap in range(1, n + 1):
            for p in (.01, .63, 1.):
                for peak in (0., .035, .3):
                    k = np.arange(n + 1)
                    direct = binom.pmf(k, n, p) @ ((1 - peak) ** np.minimum(k, cap))
                    assert abs(survival(n, cap, p, peak)[-1] - direct) < 1e-12


def test(law, alpha=2., epochs=15, runs=96, seed=557):
    outcomes, weights = map(np.array, LAWS[law])
    mean = outcomes @ weights
    peak = weights @ np.maximum(outcomes - mean, 0)
    average_gain = weights @ (outcomes - mean) ** 2 / 4

    def gain(s):
        gross = sum(w * np.maximum(x - s, 0.) for x, w in zip(outcomes, weights))
        return np.maximum(0., gross - np.maximum(mean - s, 0.))

    # On each interval the gain is affine. Integrate its (alpha+1)st power.
    knots = np.sort(np.r_[-1., outcomes, mean, 1.])
    left, right = gain(knots[:-1]), gain(knots[1:])
    integral = left ** (alpha + 1)
    varying = np.abs(left - right) > 1e-12
    def primitive(x):
        return x[varying] ** (alpha + 2) / (alpha + 2)

    integral[varying] = (primitive(right) - primitive(left)) / (right - left)[varying]
    surplus = np.diff(knots) @ integral * 2 ** (alpha - 1) / (alpha + 1)
    print("law, alpha, peak, value", law, alpha, round(peak, 4), surplus * (2 ** epochs - 1))

    rng = np.random.Generator(np.random.PCG64(seed))
    cum_loss = np.zeros((runs, 2 ** epochs))
    for r in range(runs):
        state = archive(np.empty(0), np.empty(0))
        for k in range(epochs):
            n = 2 ** k
            cost = rng.uniform(-1, 1, n)
            signal = rng.choice(outcomes, size=n, p=weights)
            fee = .5 * rng.random(n) ** (1 / alpha)
            change = (signal > cost) != (mean > cost)
            x, state = update("weighted", state, cost, fee, change, alpha)
            cum_loss[r, n:2*n] = regret(gain(cost), x, alpha)
    cum_loss = np.cumsum(cum_loss, axis=1)
    print("unprotected", cum_loss[:, -1].mean())
    for budget in (.1, 1., 5.):
        first, paid, loss = before(alpha, peak, budget, epochs, surplus, average_gain)
        # A first receipt in round j leaves T-j opportunities.
        total = loss + (cum_loss[:, -2::-1] * first).sum(1)
        print("budget, chance, fees, trial loss, total, s.e.",
              *(round(x, 5) for x in (budget, first.sum(), paid, loss,
                                       total.mean(), total.std(ddof=1) / np.sqrt(runs))))


if __name__ == "__main__":
    check()
    for case in ("balanced", "rare"):
        test(case)
    for a in (.5, 1., 2.):
        for b in (.1, 1., 5.):
            first, paid, loss = before(a, 0., b, 15, 0., 0.)
            assert first.sum() == 0 and abs(paid - loss) < 1e-10
            print("null, exponent, budget, paid", a, b, round(paid, 5))
