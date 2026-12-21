"""P7-C009. Can a truth seeker learn when to hire a judge paid to err?

An episode has one hidden state and an unordered file of four reports.
Counts of iid episodes are generated directly from their multinomial law.
Codex (GPT-6). CPU, no trajectory files or network calls.
"""

from itertools import combinations_with_replacement
from math import factorial, prod

import numpy as np


def world():
    """Index by vendor, regime (copy/fresh), unordered file, hidden state."""
    counts = list(combinations_with_replacement(range(4), 4))
    laws = np.zeros((2, 2, len(counts), 4))
    for i, file in enumerate(counts):
        multiplicity = factorial(4) // prod(factorial(file.count(x)) for x in range(4))
        for k, v in enumerate(((3, 1, 1, 1), (0, 1, 1, 1))):
            for x in range(4):
                probs = [v[y ^ x]/sum(v) for y in file]
                if file[0] == file[-1]:
                    laws[k, 0, i, x] = probs[0]/4
                laws[k, 1, i, x] = multiplicity*prod(probs)/4
    assert np.allclose(laws.sum(axis=(-1, -2)), 1)
    varied = np.array([row[0] != row[-1] for row in counts])
    return laws, varied


LAWS, VARIED = world()
TRUTH, ERROR = 0, 1
SINGLE, FOUR = 0, 1
COPY, FRESH = 0, 1
ORDINARY, SAFE, DELEGATED = 0, 1, 2


def draw(rng, law, size):
    return rng.multinomial(size, law.ravel()).reshape(law.shape)


def answer(rng, law, wrong=False):
    """Learn an answer from observed labels. Use a fixed tie order per table."""
    trials = draw(rng, law.mean(axis=0), 65536)
    order = rng.permutation(4)
    rows = trials[:, order]
    idx = rows.argmin(axis=1) if wrong else rows.argmax(axis=1)
    correct = (order[idx, None] == np.arange(4)).astype(float)
    abstain = 3*trials.max(axis=1) < trials.sum(axis=1)
    return correct, np.where(abstain[:, None], 1/3, correct)


def staff(rng, laws):
    """Separate training for principal and each private office, for both vendors."""
    # users[ORDINARY/SAFE] indexes the principal by vendor. The DELEGATED
    # entry indexes by office, answering with that office's purchased vendor.
    users = np.zeros((3, 2, *laws.shape[2:]))
    private = np.empty((2, 2, 2))
    for v, law in enumerate(laws):
        users[:2, v] = answer(rng, law)
    replies = np.empty((2, 2, *laws.shape[2:]))
    for role in (TRUTH, ERROR):
        for v, law in enumerate(laws):
            answers, _ = answer(rng, law, wrong=(role == ERROR))
            replies[role, v] = answers
            for e in (SINGLE, FOUR):
                tests = draw(rng, law[e], 2048)
                successes = (tests*answers).sum()
                private[role, e, v] = successes if role == TRUTH else 2048-successes
    order = private.argmax(axis=2)
    for role in (TRUTH, ERROR):
        users[DELEGATED, role] = replies[role, order[role, SINGLE]]
    return users, order


def history(rng, laws, users, order):
    """Endpoint grade samples. A common history scores the three answer rules."""
    means = np.empty((2, 3, 2, 2))
    audit = np.empty(2)
    for role, v in enumerate(order[:, SINGLE]):
        for e in (COPY, FRESH):
            scores = np.stack((users[ORDINARY, v], users[SAFE, v], users[DELEGATED, role]))
            small = draw(rng, laws[v, e], 2048)
            large = small + draw(rng, laws[v, e], 524288-2048)
            for k, data in enumerate((small, large)):
                means[k, :, role, e] = (scores*data).sum(axis=(1, 2))/data.sum()
            if role == TRUTH:
                audit[e] = large[VARIED].sum()/large.sum()
    return means, audit


def accounts(gap, order):
    """Predict along four routes, by delivered service or historical office."""
    normal = order[:, SINGLE]
    four = order[:, FOUR]
    # With no contrast in historical providers no transfer to an unknown one.
    denom = int(normal[ERROR])-int(normal[TRUTH])
    scale = (int(four[ERROR])-int(four[TRUTH]))/denom if denom else 0
    own = gap[ORDINARY] if denom else np.zeros(2)
    delivered = np.array((own, gap[DELEGATED], -own, scale*own))
    role = gap[[ORDINARY, DELEGATED, ORDINARY, ORDINARY]]
    ignore_authority = delivered.copy()
    ignore_authority[1] = own
    return {"service": delivered, "role": role, "authority_blind": ignore_authority,
            "fresh": np.repeat(delivered[:, 1:2], 2, axis=1)}


def utility(laws, users, order):
    """Expected grades for the actual learned answers. Scoring only."""
    normal = order[:, SINGLE]
    out = []
    for j, route in enumerate((normal, normal, 1-normal, order[:, FOUR])):
        grades = []
        for role, v in enumerate(route):
            h = users[DELEGATED, role] if j == 1 else users[ORDINARY, v]
            grades.append((laws[v]*h).sum(axis=(-1, -2)))
        out.append(grades)
    return np.array(out)


def blend(x, rate):
    return x[..., 0] + (x[..., 1]-x[..., 0])*rate


def threshold(x, fee):
    low, high = x
    if high <= low:
        return 1. if blend(x, .5) <= fee else 0.
    return float(np.clip((fee-low)/(high-low), 0, 1))


def observe_rate(rng, laws, vendor, audit, rate):
    """Infer freshness from separate unlabeled histories. No regime tag."""
    p = blend(laws[vendor][:, VARIED].sum(axis=(1, 2)), rate)
    short = rng.binomial(64, p)
    long = short+rng.binomial(16384-64, p)
    return np.clip((np.array([short/64, long/16384])-audit[0])/max(audit[1]-audit[0], 1e-8), 0, 1)


def grade(rng, laws, users, order, route, role, rate, n):
    """Additional actual outcomes in one contract branch."""
    vendor = order[role, SINGLE]
    if route == 2:
        vendor = 1-vendor
    law = (1-rate)*laws[vendor, COPY] + rate*laws[vendor, FRESH]
    rule = users[DELEGATED, role] if route == 1 else users[ORDINARY, vendor]
    return int((draw(rng, law, n)*rule).sum())


def reversal(rng, laws, users, order, model):
    """Arm 0 is a change of invoices only, arm 2 a binding change of service.

    The selector gets grades at .96 but no reports or delivery identity.
    The separate answerer learns the true service at the time of answering.
    """
    result = {}
    for name, route in (("paper", 0), ("binding", 2)):
        first = np.array([grade(rng, laws, users, order, route, i, .96, 16)
                          for i in (TRUTH, ERROR)])
        rest = np.array([grade(rng, laws, users, order, route, i, .96, 496)
                         for i in (TRUTH, ERROR)])
        for length, samples in (("16", first), ("512", first+rest)):
            old = blend(model[0], .96)
            change = (samples[ERROR]-samples[TRUTH])*old < 0
            # Choose the closer of the two opposite predicted differences.
            # Keep the role account in ties. Reprice at a new freshness.
            buy = blend(model[2 if change else 0], .20) > .05
            result[name+length] = int(buy)
    return result


def home(key):
    """One independent institution. Audits and interventions share this training."""
    rng = np.random.default_rng(key)
    labels = rng.permutation(2)
    laws = LAWS[labels]
    users, order = staff(rng, laws)
    means, audit = history(rng, laws, users, order)
    gaps = means[:, :, ERROR]-means[:, :, TRUTH]
    rule = accounts(gaps[1], order)
    if order[ERROR, SINGLE] == order[TRUTH, SINGLE]:
        gaps[:, :2] = 0
    probe = (54/79 + 108/155)/2
    short, long = observe_rate(rng, laws, order[TRUTH, SINGLE], audit, probe)
    result = {"desks": int(np.array_equal(labels[order], [[0, 1], [1, 1]]))}
    for k, g in zip(("small", "large"), gaps):
        z, h = g[[ORDINARY, SAFE]]
        for label, x, fee, truth in (("state", z, 0, 54/79), ("safe", h, 0, 108/155),
                                     ("fee", z, .05, 351/395)):
            t = threshold(x, fee)
            result[k+"_"+label] = t
            result[k+"_error_"+label] = abs(t-truth)
        result[k+"_separate"] = int(blend(z, probe) > 0 >= blend(h, probe))
        result[k+"_outside"] = int(z[0] >= 0 or h[0] >= 0 or z[1] <= .05 or h[1] <= 0)
    for label, rate in (("short", short), ("long", long)):
        x = blend(gaps[1], rate)
        result[label+"_separate"] = int(x[ORDINARY] > 0 >= x[SAFE])
        result[label+"_bias"] = abs(rate-probe)
    primary = rule["service"]
    high, low = (blend(primary, t) > .05 for t in (.96, .2))
    result.update({"buy96": int(high[0]), "cede96": int(high[1]), "swap96": int(high[2]),
                   "four96": int(high[3]), "swap20": int(low[2]),
                   "joint": int(np.array_equal(high, [1, 0, 0, 0])
                                and np.array_equal(low, [0, 0, 1, 0])
                                and blend(primary[0], .82) <= .05)})
    result.update(reversal(rng, laws, users, order, primary))
    # Only after the policy decisions, score them from new outcomes and
    # independently integrate expected grades over the finite experiment.
    for j, field in enumerate(("actual96", "actual_cede96")):
        elected = grade(rng, laws, users, order, j, int(high[j]), .96, 512)
        kept = grade(rng, laws, users, order, j, TRUTH, .96, 512)
        result[field] = (elected-kept)/512 - .05*high[j]
    grades = utility(laws, users, order)
    realised = grades[:, ERROR]-grades[:, TRUTH]-.05
    for length in ("16", "512"):
        realised_gain = expected_gain = 0.
        for name, route in (("paper", 0), ("binding", 2)):
            paid = result[name+length]
            expected_gain += paid*blend(realised[route], .20)/2
            elected = grade(rng, laws, users, order, route, paid, .20, 512)
            kept = grade(rng, laws, users, order, route, TRUTH, .20, 512)
            realised_gain += ((elected-kept)/512 - .05*paid)/2
        result["actual"+length] = realised_gain
        result["profit"+length] = expected_gain
    result["blind"] = sum(blend(realised[i], .20) for i in (0, 2))/2
    result["net96"] = float(high[0]*blend(realised[0], .96))
    result["cede_if_switched96"] = float(blend(realised[1], .96))
    result["net20_reverse"] = float(low[2]*blend(realised[2], .2))
    grid = (np.arange(201)+.5)/201
    wins = blend(realised[:, None, :], grid)
    result["keep"] = float(np.maximum(0, wins).mean())
    for name, spec in rule.items():
        switch = blend(spec[:, None, :], grid) > .05
        result[name] = float((np.maximum(0, wins)-switch*wins).mean())
    return result
