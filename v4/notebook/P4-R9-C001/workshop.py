"""One agent with public learning, physical procurement and a paid private choice."""

from fractions import Fraction as F

from patterns import counts, signature

A, B = "000100111011", "000101100111"


def public_fit(weights, target, gains):
    correction = target - sum(weights)
    return tuple(w + correction * gain / sum(gains) for w, gain in zip(weights, gains))


def edit(weights, requested_price):
    """A deliberate move on the public level set to the requested signed premium."""
    price = weights[0] - weights[1]
    shift = (requested_price - price) / 2
    return weights[0] + shift, weights[1] - shift


def market(weights, prices):
    z = weights[0] - weights[1]
    alternatives = [(F(0), "plain", F(0))]
    for name, strip, enjoyment in [("A", A, z/2), ("B", B, -z/2)]:
        cost = sum(counts(strip, len(motif))[motif] * rate for motif, rate in prices.items())
        alternatives.append((enjoyment - cost, name, cost))
    # Outside option at a tie. The examples with a directional choice are strict.
    best = max(alternatives, key=lambda a: a[0])
    return best[1], best[2]


def episode(initial_sign):
    weights = (F(initial_sign, 5), F(-initial_sign, 5))
    assert signature(A, 3) == signature(B, 3)
    # Each date genuinely refits the common task. These rates charge different
    # physical features of both products. The expensive date makes both abstain.
    stages = [(F(1), {"1": F(1, 100)}),
              (F(-1), {"1": F(1, 20)}),
              (F(3, 5), {"11": F(1, 40)}),
              (F(0), {"000": F(1, 20)})]
    rows = []
    for i, (target, rates) in enumerate(stages):
        if i == 2:
            weights = edit(weights, F(-2*initial_sign, 5))
        weights = public_fit(weights, target, (1, 1))
        assert sum(weights) == target
        choice, paid = market(weights, rates)
        rows.append((target, weights[0] - weights[1], choice, paid))
    return rows, weights


if __name__ == "__main__":
    pos, _ = episode(1)
    neg, _ = episode(-1)
    print("plus then displaced:", pos)
    print("minus then displaced:", neg)
    assert [r[3] for r in pos] == [r[3] for r in neg]
    assert [r[2] for r in pos] == ["A", "plain", "B", "B"]
    assert [r[2] for r in neg] == ["B", "plain", "A", "A"]
    # Compare the same public training and two matched signs, now with a longer defect.
    for sign in (1, -1):
        w = (F(sign, 5), F(-sign, 5))
        original = market(w, {"1": F(1, 100)})
        new = market(w, {"1": F(1, 100), "0100": F(3, 10)})
        restored = market(w, {"1": F(1, 100)})
        print("previous, new defect, restored;", sign, original, new, restored)
    # Independently vary the way public weights are trained; restore the same public output.
    w = (F(-1, 5), F(1, 5))
    for back in [(4, 1), (1, 4)]:
        final_w = public_fit(public_fit(w, F(1), (4, 1)), F(0), back)
        print("return gains", back, "public", sum(final_w), "private", final_w[0]-final_w[1],
              "purchase", market(final_w, {"1": F(1, 100)}))
