"""Finite performance of buying advice on one-bit receipts, P5-C001.
Run with Python 3.11+ and NumPy. No data files. Codex (GPT-6.3 Astra).
"""
from dataclasses import dataclass
import numpy as np


@dataclass
class Log:
    costs: np.ndarray
    sums: np.ndarray

    def values(self, costs):
        low = self.sums[np.searchsorted(self.costs, costs)]
        return np.clip(np.minimum(low, self.sums[-1] - low), 0, 0.5)

    def median(self):
        if not self.costs.size:
            return 0.
        return self.costs[np.searchsorted(self.sums[1:], self.sums[-1] / 2)]


def archive(costs, weights):
    order = np.argsort(costs)
    return Log(costs[order], np.r_[0., np.cumsum(weights[order])])


def regret(g, x, alpha):
    """Conditional expected surplus difference for thresholds g and x."""
    return (2 ** alpha) * (
        g * (g ** alpha - x ** alpha)
        - alpha / (alpha + 1) * (g ** (alpha + 1) - x ** (alpha + 1)))


def update(method, state, cost, fee, change, alpha):
    n = cost.size
    trial = 0.5 * n ** (-1 / (2 * alpha if alpha > 1 else 1 + alpha))
    # All thresholds are chosen from information available before buying.
    if method == "transform":
        right = state.sums[np.searchsorted(state.costs, cost)]
        mass = np.minimum(right, state.sums[-1] - right)
        x = np.minimum(0.5, ((alpha + 1) * mass / (2 ** alpha)) ** (1 / (1 + alpha)))
    else:
        x = state.values(cost)
    if method != "free":
        x = np.maximum(x, trial)

    # Simulate access to feedback, including forced trials.
    if method == "free":
        keep = change
    elif method == "trial":
        keep = change & (fee <= trial)
    else:
        keep = change & (fee <= x)
    weight = np.full(keep.sum(), 2. / n)
    if method == "weighted":
        weight /= (2 * x[keep]) ** alpha
    elif method == "trial":
        weight /= (2 * trial) ** alpha
    return x, archive(cost[keep], weight)


METHODS = ("weighted", "trial", "raw", "transform", "free")
LAWS = {
    "balanced": ([-.6, .6], [.5, .5]),
    "uneven": ([-.95, .12, .55], [.2, .45, .35]),
    "rare": ([-.8, .45], [.04, .96]),
}


def compare(law, alpha, runs=96, epochs=15, seed=557):
    outcomes, weights = map(np.array, LAWS[law])
    mean = outcomes @ weights
    rng = np.random.Generator(np.random.PCG64(seed))
    total = np.zeros((runs, len(METHODS) + 1))
    mse = np.zeros_like(total[:, :-1])
    for r in range(runs):
        states = [archive(np.empty(0), np.empty(0)) for _ in METHODS]
        for k in range(epochs):
            n = 2 ** k
            cost = rng.uniform(-1, 1, n)
            signal = rng.choice(outcomes, size=n, p=weights)
            fee = .5 * rng.random(n) ** (1 / alpha)
            change = (signal > cost) != (mean > cost)
            g = sum(p * np.maximum(x - cost, 0.) for x, p in zip(outcomes, weights))
            g = np.maximum(0., g - np.maximum(mean - cost, 0.))
            total[r, -1] += regret(g, 0., alpha).sum()  # never consult
            for j, method in enumerate(METHODS):
                x, states[j] = update(method, states[j], cost, fee, change, alpha)
                loss = regret(g, x, alpha)
                if alpha == 1:
                    assert np.allclose(loss, (g - x) ** 2)
                assert loss.min() >= -1e-11
                total[r, j] += loss.sum()
        mse[r] = [(state.median() - mean) ** 2 for state in states]
    print(f"{law:9} {alpha:4g}   mean {mean:.4g}   {2 ** epochs - 1} offers")
    print(" loss    ", total.mean(0).round(4))
    print(" s.e.    ", (total.std(0, ddof=1) / np.sqrt(runs)).round(4))
    print(" rms     ", np.sqrt(mse.mean(0)).round(4))
    dif = total[:, 1:] - total[:, :1]
    print(" pair SE ", (dif.std(0, ddof=1) / np.sqrt(runs)).round(4))
    return total, mse


if __name__ == "__main__":
    print(*METHODS, "never")
    example = archive(np.array([.5, -.5, -.1]), np.array([.2, .1, .24]))
    assert np.allclose(example.values(np.array([-1., -.2, .2, .9])), [0., .1, .2, 0.])
    assert example.median() == -.1
    for scenario in LAWS:
        for exponent in (.5, 1., 2.):
            compare(scenario, exponent)
