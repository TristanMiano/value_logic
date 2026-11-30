"""Compare an impersonal landscape with restoration to a particular historical sign."""

from fractions import Fraction as F
from functools import cache

from displace import transitions


def step(i, model, mobility):
    if model != "archive":
        return transitions(i, mobility, model == "landscape")
    # The left founder was zero. The right founder's experiment is its reflection.
    out = {}
    for j in [i - 1, i + 1]:
        if 0 <= j <= 8:
            out[j] = mobility / 2 * (1 if j < i else F(1,4))
    out[i] = 1 - sum(out.values())
    return out


def outcomes(model, test, horizon, mobility=F(1)):
    start, upper = (2,4) if test == "local" else (4,8)
    mass = {start: F(1)}
    for _ in range(horizon):
        new = {}
        for i, p in mass.items():
            row = {i: F(1)} if i in (0, upper) else step(i, model, mobility)
            for j, prob in row.items():
                new[j] = new.get(j, 0) + p * prob
        mass = new
    return mass.get(0,0), mass.get(upper,0), 1 - mass.get(0,0) - mass.get(upper,0)


def recorded(model, test, horizon, mobility, interim):
    last = outcomes(model, test, horizon, mobility)
    if not interim:
        return last
    early = outcomes(model, test, horizon // 2, mobility)
    return early[0], early[1], last[0] - early[0], last[1] - early[1], last[2]


def diagnosis(horizon, n=4, mobility=F(1), interim=False):
    models = ["free", "landscape", "archive"]
    likelihood = {test: list(zip(*(recorded(m, test, horizon, mobility, interim) for m in models)))
                  for test in ["local", "center"]}
    prior = tuple([F(1,3)] * 3)

    @cache
    def score(weights, sequence, adaptive):
        if not sequence:
            return max(weights), None
        options = ["local", "center"] if adaptive else sequence[:1]
        values = []
        for t in options:
            follow = [score(tuple(w * p for w,p in zip(weights, row)), sequence[1:], adaptive)[0]
                      for row in likelihood[t]]
            values.append((sum(follow), t))
        return max(values)

    fixed = [("local",)*n, ("center",)*n, ("local", "center")*(n//2)]
    print("opportunities", horizon, "mobility", mobility, "keep midway result", interim)
    for m in models:
        print(m, "local and center (old, other boundary, unresolved)",
              [[round(float(p), 4) for p in outcomes(m, t, horizon, mobility)]
               for t in ["local", "center"]])
    print("best final diagnostic accuracy, local / center / mixed",
          [round(float(score(prior, seq, False)[0]), 5) for seq in fixed])
    value, first = score(prior, fixed[0], True)
    print("adaptive", round(float(value), 5), "first", first)


if __name__ == "__main__":
    for horizon, speed in [(8, F(1)), (16, F(1)), (16, F(1,4))]:
        diagnosis(horizon, mobility=speed)
    diagnosis(16, interim=True)
