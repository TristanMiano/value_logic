"""Exact finance, selective-outcome audits and standards made from fresh work."""

from fractions import Fraction as F
from itertools import product


def funded():
    # Independent uniform-price offers. A common fair discovery reveals which
    # type pays 1 and which pays 0. Reversing tastes leaves information valuable.
    without = F(1, 8)  # integral of 1/2 - price on [0,1/2]
    informed = F(1, 4)  # half the integral of 1 - price on [0,1]
    gains = [(informed - without) * n for n in (32, 24, 24)]
    assert gains == [4, 3, 3]
    assert max(gains[:2]) < 6 <= sum(gains[:2]) < 8 <= sum(gains)
    for cost, pledges in ((6, (F(7, 2), F(5, 2), 0)),
                          (8, (F(7, 2), F(5, 2), 2))):
        assert sum(pledges) == cost
        assert all(0 <= pledge <= gain for pledge, gain in zip(pledges, gains))
    print("beneficiaries, minimum future weight for cost 8:", gains, F(8 - 7, 3))


def common_rate(p):
    return F(8, 11) * (3 * p**2 - 2 * p**3) + F(3, 22)


def audit():
    delta = F(3, 22)
    for p in (F(i, 20) for i in range(21)):
        f = common_rate(p)
        for task in (1, -1):
            coverage = (1 + p) / 4 if task == 1 else (2 - p) / 4
            public = (coverage * f, coverage * (1 - f))
            for sign in (1, -1):
                q = f + sign * task * delta / 2
                assert public[0] <= q <= public[0] + 1 - coverage
                # Probability of publishing conditional on actual success/failure.
                retention = public[0] / q, public[1] / (1 - q)
                assert all(0 <= retain <= 1 for retain in retention)
                assert (q * retention[0], (1 - q) * retention[1]) == public
                for rho in (F(1, 10), F(1, 2), F(1)):
                    # Independent follow-up of an otherwise missing outcome.
                    audited_success = (q - public[0]) * rho
                    assert public[0] + audited_success / rho == q
    assert [common_rate(F(i, 4)) for i in (1, 2, 3)] == [F(i, 4) for i in (1, 2, 3)]
    f = F(1, 2)
    coverage = F(3, 8)
    missing_success = [(f + sign * delta/2 - coverage*f) / (1 - coverage)
                       for sign in (1, -1)]
    assert missing_success == [F(67, 110), F(43, 110)]
    advantage = delta * (missing_success[0] - F(1, 2))
    assert advantage == F(9, 605)
    print("common contrast magnitudes, missing-case rates, audit fee for 100 decisions:",
          delta, [str(x) for x in missing_success], 100 * advantage)


def series(p, offset, gain, lengths=(1, 2, 3, 4)):
    return tuple(offset + gain * p**n for n in lengths)


def infer(readings):
    first, second, third = readings[:3]
    return (third - second) / (second - first)


def standards():
    old = series(F(2, 3), F(1, 10), F(3, 5))
    drift = series(F(2, 3), F(1, 5), F(3, 5))
    change = series(F(1, 3), F(2, 5), F(3, 5))
    assert drift[:2] == change[:2] and old[0] != drift[0]
    assert abs(drift[2] - change[2]) == F(2, 45)
    for readings in (old, drift, change):
        p = infer(readings)
        assert readings[3] - readings[2] == p * (readings[2] - readings[1])
        print("first three market readings, recovered job probability:",
              [str(x) for x in readings[:3]], p)

    # Check all vertices of the finite-error box for the threshold decision.
    for readings in (change, drift):
        for signs in product((-1, 1), repeat=3):
            approx = [x + s*F(1, 200) for x, s in zip(readings, signs)]
            assert (infer(approx) > F(1, 2)) == (infer(readings) > F(1, 2))

    # Fixed unobserved worker type common to every job within a bundle.
    for n in range(1, 15):
        homogeneous = F(1, 2) + F(1, 4)*F(1, 2)**n
        mixture = F(1, 4) + F(1, 2)*(F(1, 2) + F(1, 2)*F(1, 2)**n)
        assert homogeneous == mixture
    def mixture_moment(j):
        return (F(1, 4)**j + F(3, 4)**j) / 2

    weighted = []
    for n in range(1, 4):
        weighted.append((mixture_moment(n+2) - mixture_moment(n+1)) /
                        (mixture_moment(n+1) - mixture_moment(n)))
    assert weighted[0] < weighted[1] < weighted[2]
    print("successive ratio diagnostic for mixed interior rates:", [str(x) for x in weighted])


if __name__ == "__main__":
    funded()
    audit()
    standards()
