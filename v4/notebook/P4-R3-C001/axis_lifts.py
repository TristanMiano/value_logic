"""Which windings are compatible with uncertain line measurements and a speed limit?"""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor
from random import Random


def winding_witnesses(times, readings, errors, speed):
    """One exact lifted path (values at the times) per feasible winding."""
    n = len(times)
    assert n == len(readings) == len(errors) and n > 0 and speed >= 0
    assert times[0] == 0 and all(a < b for a, b in zip(times, times[1:])) and times[-1] < 1
    assert all(0 <= e < F(1, 2) for e in errors)
    shifts = (-1, 0, 1)
    distances = {(i, j, q): speed*abs(times[j]+q-times[i])
                 for i in range(n) for j in range(n) for q in shifts}
    edges = [(i, j, q, floor(d + errors[i]+errors[j]+readings[i]-readings[j]))
             for (i, j, q), d in distances.items()]
    witnesses = {}
    for winding in range(-floor(speed), floor(speed)+1):
        # Integer shortest-path potentials from a new source with zero edges.
        k = [0]*n
        for _ in range(n):
            changed = False
            for i, j, q, c in edges:
                new = k[i] + c - q*winding
                if new < k[j]:
                    k[j] = new
                    changed = True
            if not changed:
                break
        else:
            continue
        centers = [y+offset for y, offset in zip(readings, k)]
        # Lower Lipschitz envelope, evaluated at each actual observation.
        values = [max(centers[j]+q*winding-errors[j]-distances[i,j,q]
                      for j in range(n) for q in shifts) for i in range(n)]
        assert all(abs(v-c) <= e for v, c, e in zip(values, centers, errors))
        assert all(abs(v1-v0) <= speed*(t1-t0)
                   for t0, t1, v0, v1 in zip(times, [*times[1:], 1],
                                             values, [*values[1:], values[0]+winding]))
        witnesses[winding] = values
    if witnesses:
        assert list(witnesses) == list(range(min(witnesses), max(witnesses)+1))
    return witnesses


def brute_windings(times, readings, errors, speed):
    """Independent finite lift search and forward propagation of intervals."""
    n = len(times)
    options = [range(ceil(readings[0]-errors[0]-speed*t-y-e),
                     floor(readings[0]+errors[0]+speed*t-y+e)+1)
               for t, y, e in zip(times[1:], readings[1:], errors[1:])]
    answer = set()
    for offsets in product(*options):
        lo0, hi0 = readings[0]-errors[0], readings[0]+errors[0]
        if n == 1:
            return set(range(-floor(speed), floor(speed)+1))
        lo, hi = None, None
        for i, k in enumerate(offsets, 1):
            dt = times[i]-times[i-1]
            lower, upper = readings[i]+k-errors[i], readings[i]+k+errors[i]
            lo = lower if lo is None else max(lower, lo-speed*dt)
            hi = upper if hi is None else min(upper, hi+speed*dt)
            lo0, hi0 = max(lo0, lo-speed*times[i]), min(hi0, hi+speed*times[i])
            if lo > hi or lo0 > hi0:
                break
        else:
            # The final endpoint must be the initial value plus an integer.
            last = speed*(1-times[-1])
            answer.update(w for w in range(-floor(speed), floor(speed)+1)
                          if max(lo0, lo-last-w) <= min(hi0, hi+last-w))
    return answer


def uncovered_point(times, radii):
    """A point outside all open arcs on the period-one circle, if it exists."""
    endpoints = {(t+s*r) % 1 for t, r in zip(times, radii) for s in (-1, 1)}
    for p in sorted(endpoints):
        if all(min((p-t) % 1, (t-p) % 1) >= r for t, r in zip(times, radii)):
            return p
    return None


def common_readings(times, errors, speed, center):
    # Put one differential slip around 'center'. The two possible actual
    # fields wind 0 and 1. Use the remaining speed for a full sum turn.
    def delta(t):
        u = t-center+F(1, 2)
        return floor(u) + min(max(2*speed*((u % 1)-F(1, 2))+F(1, 2), 0), 1)

    def summation(t):
        return (2*speed*t-(delta(t)-delta(0)))/(2*speed-1)

    readings = []
    for t, e in zip(times, errors):
        d, s = delta(t), summation(t)
        a, b = (s+d)/2, (s-d)/2
        b += floor(a-b+F(1, 2))
        assert abs(a-b) <= 2*e
        readings.append(((a+b)/2) % 1)
    return readings


def demo():
    V, e = F(3), F(1, 40)
    for n in (4, 5, 6, 7):
        times = [F(i,n) for i in range(n)]
        errors = [e]*n
        wind = winding_witnesses(times, times, errors, V)
        center = uncovered_point(times, [(F(1,2)-2*e)/(2*V)]*n)
        second = None if center is None else list(winding_witnesses(
            times, common_readings(times, errors, V, center), errors, V))
        print(f"{n} equally spaced: observed half-turn {list(wind)}, "
              f"design admits mixed-parity data {second}")
    # Exact boundary: open arc endpoints that only touch allow both windings.
    t = [F(i,4) for i in range(4)]
    assert set(winding_witnesses(t, t, [F(0)]*4, V)) >= {0, 1}


def census():
    rng = Random(3182026)
    counts = [0]*3
    for _ in range(600):
        n = rng.randint(2, 6)
        t = [F(x,24) for x in [0, *sorted(rng.sample(range(1,24), n-1))]]
        y = [F(rng.randrange(12),12) for _ in t]
        e = [F(rng.randrange(5),24) for _ in t]
        V = F(rng.choice([2,3,4,5,6]), 2)
        ws = set(winding_witnesses(t, y, e, V))
        assert ws == brute_windings(t, y, e, V)
        counts[0 if not ws else 1 if len(ws) == 1 else 2] += 1
        # Diagnose precisely when the actual uniform half-turn is identifiable.
        obs = set(winding_witnesses(t, t, e, V))
        uncovered = uncovered_point(t, [(F(1,2)-u)/(1+V) for u in e])
        assert (uncovered is None) == (obs == {1})
        # Either every observation determines parity or we can construct data
        # exhibiting both parities. Infeasible data certify no actual field.
        center = uncovered_point(t, [(F(1,2)-2*u)/(2*V) for u in e])
        if center is None:
            assert len({w % 2 for w in ws}) <= 1
        else:
            readings = common_readings(t, e, V, center)
            assert set(winding_witnesses(t, readings, e, V)) >= {0, 1}
    print("600 independent interval checks, infeasible / unique / multiple:", counts)


if __name__ == "__main__":
    demo()
    census()
