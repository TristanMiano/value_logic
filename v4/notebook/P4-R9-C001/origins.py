"""Origin receipts and continuing selection on a diminishing home workload."""
from fractions import Fraction as F
from math import comb, exp, log, sqrt


def forecast(discordance, histories, reliability):
    """Predict a new preference where the old useful feature and its proxy conflict."""
    answer = F(0)
    for useful in range(histories + 1):
        mass = (comb(histories, useful) * discordance ** useful
                * (1 - discordance) ** (histories - useful))
        # Symmetric hypotheses. Randomize at a tie.
        classification = F(0)
        for correct in range(useful + 1):
            votes = comb(useful, correct) * reliability ** correct * (1 - reliability) ** (useful - correct)
            if 2 * correct >= useful:
                classification += votes * (F(1, 2) if 2 * correct == useful else 1)
        answer += mass * ((1 - reliability) + (2 * reliability - 1) * classification)
    return answer


def successors(x, premium, revision):
    """Weighted copying, then a fair redraw with the specified probability."""
    copied = x * (1 + premium) / (1 + premium * x)
    return (1 - revision) * copied + revision / 2


def trajectory(start, steps, schedule):
    x = start
    for t in range(steps):
        premium, revision = schedule(t + 10)
        x = successors(x, premium, revision)
    return x


def main():
    for discordance in (F(0), F(1, 10), F(1)):
        for histories in (1, 3, 5):
            acc = forecast(discordance, histories, F(4, 5))
            print("formation", str(discordance), histories, str(acc), round(float(acc), 7))
    assert forecast(F(0), 5, F(4, 5)) == F(1, 2)
    assert forecast(F("0.1"), 1, F("0.8")) == F(".518")
    assert forecast(F(1), 1, F("0.8")) == F(".68")
    assert forecast(F(1), 3, F("0.8")) == F(".7376")

    horizon = 100_000
    schedules = {
        "no visits, persistent revision": lambda t: (0, .01),
        "both rates fall as 1/t": lambda t: (3 / t, 4 / t),
        "home premium falls faster": lambda t: (3 / t**2, 4 / t),
        "both rates fall as 1/t^2": lambda t: (3 / t**2, 4 / t**2),
        "revision closes, 1/t visits": lambda t: (3 / t, 0),
    }
    limits = {name: [trajectory(start, horizon, schedule) for start in (.1, .9)]
              for name, schedule in schedules.items()}
    for name, values in limits.items():
        print(name, *(f"{v:.9f}" for v in values))
    root = (3 - 4 + sqrt(3**2 + 4**2)) / 6
    assert abs(root - 2 / 3) < 1e-15
    assert all(abs(x - root) < .0001 for x in limits["both rates fall as 1/t"])
    assert all(abs(x - .5) < .0001 for x in limits["home premium falls faster"])
    assert limits["both rates fall as 1/t^2"][1] - limits["both rates fall as 1/t^2"][0] > .4
    # With no revision at any date, the log odds changes add exactly.
    gain = sum(log(1 + 3 / t) for t in range(10, 10 + horizon))
    for start, x in zip((.1, .9), limits["revision closes, 1/t visits"]):
        predicted = 1 / (1 + (1 - start) / start * exp(-gain))
        assert abs(x - predicted) < 2e-12


if __name__ == "__main__":
    main()
