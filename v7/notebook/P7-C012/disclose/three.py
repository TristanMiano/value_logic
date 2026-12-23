"""P7-C012, Codex (GPT-6). State-by-state check under uniform [0,1] prices."""
from fractions import Fraction as Q
from itertools import combinations

p = [Q(1, 3)] * 3
A = B = [Q(1, 5), Q(1, 2), Q(4, 5)]
t, h, s = Q(1, 5), Q(1, 6), Q(1, 12)
D = 1 - t
L = [D, 1 + 2*t, D]
q = [u * v for u, v in zip(p, L)]
assert sum(q) == 1


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def experiment(paths):
    """One likelihood vector per outcome. Integrate the owner's own receipts."""
    assert all(sum(column) == 1 and min(column) > 0 for column in zip(*paths))
    payoff = Q(0)
    for probs in paths:
        owner = [pi * r for pi, r in zip(p, probs)]
        successor = [qi * r for qi, r in zip(q, probs)]
        x = dot(owner, A) / sum(owner)
        b = dot(successor, B) / sum(successor)
        assert min(x, Q(1, 2)) <= b <= max(x, Q(1, 2))
        payoff += sum(m * (a*b - b**2/2) for m, a in zip(owner, A))
    return payoff


def run():
    base = experiment([[1, 1, 1]])
    coarse, fine = [], []
    for u in (-1, 1):
        z = [pi + u*h*a for pi, a in zip(p, (-1, 0, 1))]
        coarse.append([zi / (2*pi) for zi, pi in zip(z, p)])
        for v in (-1, 1):
            y = [zi + v*s*a for zi, a in zip(z, (1, -2, 1))]
            assert dot(y, A) == dot(z, A) and sum(y) == 1
            fine.append([yi / (4*pi) for yi, pi in zip(y, p)])
        assert [a + b for a, b in zip(*fine[-2:])] == coarse[-1]
    first, second = experiment(coarse), experiment(fine)
    delta, eta = (A[2] - A[0])*h, 6*t*s
    loss = D*delta**2*eta**2 * (3*D - 2 + (2 - D)*eta**2) / (2*(1 - eta**2)**2)
    assert first - base == delta**2 * D * (2 - D) / 2
    assert first - second == loss > 0
    for i, j in combinations(range(3), 2):
        imin, imax = sorted([L[i], L[j]])
        assert imax <= 2 * imin
    for label, v in zip(("silent", "first", "second", "loss"), (base, first, second, loss)):
        print(f"{label:>6}  {str(v):>15}   {float(v):.10f}")


if __name__ == "__main__":
    run()
