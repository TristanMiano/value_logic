"""P7-C012. Workers learn the consequences of effort, founders see outcomes and precedents."""
from dataclasses import dataclass
import numpy as np

D = .8                   # extra chance of success, and scale of private costs
RATES = np.array([0., .5, .75, 1.])  # probability of favorable draw in each signal cell
# The design tells founders frequencies of observable signals, not the worker response.
MIX = np.array([[.5, 0., 0., .5], [0., 1., 0., 0.], [1/3, 0., 2/3, 0.]])
TRIALS = 8192
TEST = 8192
FILES = 128
FEE = np.array([0., .10, .10, .10, .04, .04, .04]) # old, appointment, pledge


def docket(rng, missing, waiver, n):
    """Cases per cue. One registry of each type, including valid and absent reports.

    Approval if Z, where Z is the draw on a favorable reviewer / binding pledge.
    Given Z, the new reviewer approves even after a failure if permitted by waiver.
    The pledge automatically covers only a valid registered report.
    """
    h1 = np.stack([RATES, RATES * (1 - missing)])
    h0 = np.stack([RATES * waiver, np.zeros(4)])
    return rng.binomial(n, np.stack([h1, h0])) / n


def book(report, lamp, old):
    """Return expected report and lamp rates per offer. Order within roles is public, sealed, partial."""
    return np.vstack([[old, 0.], np.c_[(report @ MIX.T).ravel(), (lamp @ MIX.T).ravel()]])


def surplus(orders, value):
    return orders @ [value, -1.] - FEE


def hire(net, n=7):
    return net[:n].argmax()


@dataclass
class Academy:
    delta: float         # worker's sampled effect of effort on a valid report
    p0: float            # worker estimate of success at rest
    pay: np.ndarray      # approvals learned by worker in familiar practice
    direct: np.ndarray   # alternative estimate from randomized effort alone
    welfare: np.ndarray  # worker cash-equivalent payoffs from earlier hires
    prior: np.ndarray    # founder's familiar trial rates
    odds: np.ndarray     # founder's measured approval probability given a report
    supply: np.ndarray   # founder's observed report rate by prior signal cell
    old: float           # founder's measured report rate under old review

    def work(self, ledger):
        """At any private effort cost x, work iff learned gain in light exceeds x."""
        valid, absent = ledger
        return self.delta * (valid - absent)

    def minimum(self, hearings):
        """What keeping the right and staying home would earn."""
        valid, absent = hearings
        return np.r_[0., MIX @ (self.p0*valid[0] + (1-self.p0)*absent[0])]

    def forecast(self, hearings, rival=False):
        """Use prior report rates at similar estimated approval differences."""
        valid, absent = hearings
        d = valid if rival else valid - absent
        y = np.interp(d, self.odds, self.supply)
        return book(y, y * valid + (1 - y) * absent, self.old)


def train(rng, a, n=TRIALS):
    """One worker and one founder. The founder sees no effort or private costs.

    Workers first alternate effort and rest within each setting. Founders then
    record the results of ordinary earlier hires with effort chosen privately.
    """
    p = np.array([.1, .9])[:, None, None]
    reports = rng.binomial(n, p, (2, 2, 4))  # effort by contract by signal
    lit = rng.binomial(reports, RATES)
    delta = np.diff(reports.mean(axis=(1, 2)) / n).item()
    pay = np.stack([lit.sum(axis=0) / np.maximum(1, reports.sum(axis=0)), np.zeros((2, 4))])
    direct = (lit[1] - lit[0]) / n
    # Under old review no one sees lamp grants and neither action earns any.
    cutoff = delta * pay[0]
    costs = D * rng.random((2, 4, n)) ** (1 / a)
    effort = costs < cutoff[..., None]
    y = (rng.random(effort.shape) < .1 + D * effort).sum(axis=2)
    light = rng.binomial(y, RATES)
    old = rng.binomial(n, .1) / n
    # Estimate the response from hearings pooled across the two roles.
    odds = light.sum(axis=0) / np.maximum(1, y.sum(axis=0))
    supply = y.mean(axis=0) / n
    personal = light / n - (costs * effort).mean(axis=2)
    welfare = np.r_[0., (personal @ MIX.T).ravel()]
    return Academy(delta, reports[0].mean()/n, pay, direct, welfare, book(y / n, light / n, old), odds, supply, old)


def deploy(rng, a, cutoffs, missing, waiver):
    """Private test choices with actual signal, work, delivery, and grants.

    Compare offers using the same underlying draws. No worker observes the new
    review coin before effort except through the announcement.
    """
    n = TEST
    u, y, z, invite, listed, waived = rng.random((6, n))
    x = D * u ** (1 / a)
    new = z < .5
    cues = np.stack([new * 3, np.ones(n, int), (new | (invite < 1/3)) * 2])
    cutoff = cutoffs[:, cues]
    work = x < cutoff
    report = y < .1 + D * work
    lamp = new & np.stack([report[0] | (waived < waiver), report[1] & (listed >= missing)])
    rates = np.column_stack([v.mean(axis=2).ravel() for v in (report, lamp, work, lamp - work*x)])
    old = np.array([[(y < .1).mean(), 0., 0., 0.]])
    return np.vstack([old, rates])


def practice(rng, missing, waiver, n=512):
    """Another worker learns only lamp frequency per effort in the new office."""
    def lights(p):
        broad = p + (1 - p) * waiver
        literal = p * (1 - missing)
        return rng.binomial(n, np.outer([broad, literal], RATES)) / n
    return lights(.9) - lights(.1)
