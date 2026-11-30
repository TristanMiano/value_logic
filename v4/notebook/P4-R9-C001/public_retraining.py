"""Closed public retraining paths with fixed or adaptive gradient methods."""

from dataclasses import dataclass, field

import numpy as np


PUBLIC = np.array([[1., 0., 1.], [0., 1., 1.]])
PRIVATE = np.array([-1., -1., 1.])
RECTANGLE = ((1., 0.), (1., 1.), (0., 1.), (0., 0.))
METHODS = ("euclidean", "fixed", "adagrad", "reset")
TOLERANCE = 1e-9


@dataclass
class Judge:
    weights: np.ndarray
    memory: np.ndarray = field(default_factory=lambda: np.full(3, .01))

    @classmethod
    def with_price(cls, price):
        return cls(price * PRIVATE / (PRIVATE @ PRIVATE))

    @property
    def price(self):
        return float(PRIVATE @ self.weights)

    def copy(self):
        return Judge(self.weights.copy(), self.memory.copy())

    def edit_price(self, price):
        self.weights += (price - self.price) * PRIVATE / (PRIVATE @ PRIVATE)

    def buys_a(self, surcharge):
        return self.price > surcharge

    def fit(self, target, method, rate=.15):
        if method == "reset":
            self.memory.fill(.01)
        for step in range(30_001):
            residual = PUBLIC @ self.weights - target
            if max(abs(residual)) <= TOLERANCE:
                return step
            if step == 30_000:
                raise RuntimeError(f"Unresolved {target} with {method}: {residual}")
            gradient = PUBLIC.T @ residual
            if method in ("adagrad", "reset"):
                self.memory += gradient**2
                direction = gradient / np.sqrt(self.memory)
            elif method == "fixed":
                direction = np.array([2., 1., .5]) * gradient
            elif method == "euclidean":
                direction = gradient
            else:
                raise ValueError(method)
            self.weights -= rate * direction


def trajectory(judge, targets, method, rate=.15):
    prices = [judge.price]
    steps = []
    for target in targets:
        steps.append(judge.fit(np.asarray(target), method, rate=rate))
        prices.append(judge.price)
    return np.asarray(prices), sum(steps)


def experiment():
    reverse = tuple(reversed(RECTANGLE[:-1])) + (RECTANGLE[-1],)
    negative = tuple((-a, -b) for a, b in RECTANGLE)
    paths = {"quiet": ((0., 0.),), "retraced": ((1., 0.), (0., 0.)),
             "rectangle": RECTANGLE, "reverse": reverse, "negative": negative}
    for method in METHODS:
        for name, targets in paths.items():
            first, second = Judge.with_price(-.2), Judge.with_price(.2)
            p, steps = trajectory(first, targets, method)
            q, _ = trajectory(second, targets, method)
            assert np.allclose(q-p, .4, rtol=0, atol=3e-8)
            assert max(abs(PUBLIC @ first.weights)) <= TOLERANCE
            if method == "euclidean":
                assert np.allclose(p, -.2)
            if method == "fixed":
                assert abs(p[-1]+.2) < 3e-9
            print(method, name, "prices from negative start", np.round(p, 5).tolist(),
                  "pair purchases at 0 / .10", (first.buys_a(0.), second.buys_a(0.)),
                  (first.buys_a(.10), second.buys_a(.10)), "updates", steps)
    # The changed holder and an unedited reference resume in the same
    # public state, with the same optimizer and its full previous memory.
    trained = Judge.with_price(.2)
    trajectory(trained, RECTANGLE, "adagrad")
    original, edited = trained.copy(), trained.copy()
    edited.edit_price(-.20)
    displacement = original.price - edited.price
    assert original.buys_a(.10) and not edited.buys_a(0.)
    assert np.allclose(PUBLIC @ original.weights, PUBLIC @ edited.weights, atol=1e-14)
    quiet, quiet_steps = trajectory(edited, ((0., 0.),), "adagrad")
    p, _ = trajectory(original, negative, "adagrad")
    q, _ = trajectory(edited, negative, "adagrad")
    assert quiet_steps == 0 and np.allclose(p-q, displacement, atol=3e-8)
    print("verified private edit, quiet and negative public cycle",
          np.round(quiet, 5), np.round(p, 5), np.round(q, 5))
    # Exploratory controls: equalize every weight before a common challenge,
    # retaining only the accumulated gradient history of the earlier work.
    for warm_loops in (0, 1, 2, 4, 8):
        warm = Judge.with_price(-.2)
        for _ in range(warm_loops):
            trajectory(warm, RECTANGLE, "adagrad")
        warm.weights = Judge.with_price(-.2).weights
        start_memory = warm.memory.copy()
        prices, steps = trajectory(warm, RECTANGLE, "adagrad")
        print("previous rectangles, memory, start/end, new updates", warm_loops,
              np.round(start_memory, 3), np.round(prices[[0,-1]], 6), steps)
    # A reset with unequal, non-cancelling edge lengths can still produce drift.
    for a in (.25, .5, 1., 2.):
        triangle = ((a, 0.), (a, a), (0., 0.))
        for method in ("reset", "adagrad"):
            prices, steps = trajectory(Judge.with_price(-.2), triangle, method)
            print("triangle scale, method, change, updates", a, method,
                  round(prices[-1]-prices[0], 6), steps)
    for follow in (True, False):
        histories = []
        for start in (-.2, .2):
            judge = Judge.with_price(start)
            prices = [start]
            for _ in range(3):
                course = RECTANGLE if judge.buys_a(0.) == follow else negative
                trajectory(judge, course, "adagrad")
                prices.append(judge.price)
            histories.append(np.round(prices, 5).tolist())
        print("select course following initial purchase on this round", follow, histories)


if __name__ == "__main__":
    experiment()
