"""Which paid calibration job finances learning a relative convention?"""

import numpy as np

from rule_accounts import NATIVE, PRACTICE, distributions, mirror, outside


class TestMarket:
    def __init__(self):
        masses, halves, diffs = [], [], []
        quotes = []
        for h in range(len(PRACTICE)):
            mass, b, joint = distributions(NATIVE, h)
            a = joint / mass[:, None]
            halves.append((a + a[:, mirror(9)]).T / 2)
            diffs.append((a - a[:, mirror(9)]).T / 2)
            masses.append(mass)
            quotes.append(b)
        self.mass = np.array(masses)[:, None, :]
        self.e = np.array(halves)
        self.v = np.array(diffs)
        b = np.array(quotes)[:, :, None]
        self.base = ((b**2 + (1 - b)**2) / 4)[:, :, 0]
        self.g0 = self.base + np.sum(self.mass * (self.e - b)**2, axis=2) / 2
        self.g1 = np.sum(self.mass * (self.e - b) * self.v, axis=2)
        self.g2 = np.sum(self.mass * self.v**2, axis=2) / 2
        self.cbar = self.g2.mean() * 2
        self.informative = self.g2 > 0
        self.blind_best = np.max(self.g0[~self.informative])

    def gross(self, z):
        return self.g0 + z * self.g1 + z**2 * self.g2

    def future(self, z):
        q = self.e + z * self.v
        return (self.cbar * (1-z**2)**2 / 4
                * np.sum(self.mass * self.v**2 / (q * (1-q)), axis=2))

    def threshold(self, z):
        g = self.gross(z)[self.informative]
        f = self.future(z)[self.informative]
        if np.max(g) > self.blind_best:
            return 0.
        if np.max(f) == 0:
            return float('inf')
        return float(np.min((self.blind_best - g) / f))

    def first(self, z, n, tol=1e-12):
        g, f = self.gross(z), self.future(z)
        total = g + n * f
        # Financial ties within numerical resolution choose the first public file.
        h, x = np.argwhere(total >= total.max() - tol)[0]
        return int(h), int(x), float(g[h,x]), float(f[h,x])


def label(h, x):
    return format(PRACTICE[h], "07b")[::-1], format(outside(9)[x], "09b")[::-1]


def main():
    market = TestMarket()
    print("informative and all jobs", market.informative.sum(), market.g0.size,
          "blind best", market.blind_best, "mean odd square", market.cbar)
    for z in (0, .1, .25, .5, .75, .9, .99, 1):
        print("mean sign", z, "critical number of future users", market.threshold(z))
    for n in (0, 1, 12, 15, 16, 20, 50, 100):
        h,x,g,f = market.first(0, n)
        print(n, *label(h,x), f"present {g:.8f}", f"future per user {f:.8f}")
    grid = np.linspace(0,1,101)
    thresholds = [market.threshold(z) for z in grid]
    print("grid maximum", max(thresholds), "at", grid[np.argmax(thresholds)])


if __name__ == "__main__":
    main()
