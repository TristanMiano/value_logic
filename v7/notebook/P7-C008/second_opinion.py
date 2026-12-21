"""Exact checks with paired raw signals, including shared-file controls."""
import itertools as it
from pathlib import Path
import csv
import sys

from sympy import Matrix, Rational, diag, ones, zeros


def center(f):
    return (f-ones(f.rows, 1)*f[-1])[:-1, :]


def recover(values):
    steps = Matrix.hstack(*(a-b for a, b in zip(values, values[1:])))
    # Restricted inverse: combine successive drops to obtain the first drop.
    # Apply the same combination to the prices' first differences.
    dif = steps[:, :-1]-steps[:, 1:]
    coefficients, parameters = dif.gauss_jordan_solve(steps[:, 0])
    coefficients = coefficients.subs({p: 0 for p in parameters})
    return values[0]-steps[:, :-1]*coefficients, steps[:, :-1].rank()


def check(d, signals):
    pi = Matrix(range(1, d+1))
    pi = pi/sum(pi)
    base = diag(*pi)
    u = Matrix([k*k for k in range(d)])
    b = Matrix([Rational(1, i+1) for i in range(d)])
    n = linked = answered = copied_fools = low_rank = 0
    maxrank = copy_recovered = 0
    for row_ids in it.product(range(len(signals)), repeat=d):
        n += 1
        S = Matrix([signals[i] for i in row_ids])/2
        S = S[:, [j for j in range(S.cols) if sum(S[:, j]) > 0]]
        reports = S.T*pi
        conditional = diag(*(1/p for p in reports))
        # Use a joint distribution of the two reviewers' signals. Copying
        # replaces this joint law by the diagonal of the signal frequencies.
        fresh = conditional*(S.T*base*S)
        copied = conditional*diag(*reports)
        first = conditional*S.T*base*u
        for a in (Rational(0), Rational(1, 3), Rational(4, 5), Rational(1)):
            first_price = a*u+(1-a)*S*first
            delta = u-first_price
            if delta.is_zero_matrix:
                continue
            answered += 1
            for J in (fresh, copied):
                second_price = a*u+(1-a)*S*J*first
                num = delta.dot(base*delta)
                den = u.dot(base*(u-2*first_price+second_price))
                estimate = 1-num/den
                if J is fresh:
                    assert estimate == a
                elif estimate != a:
                    assert a < estimate <= 1
                    copied_fools += 1
            c = Rational(2, 5)
            J = c*copied+(1-c)*fresh
            second_price = a*u+(1-a)*S*J*first
            third_price = a*u+(1-a)*S*J*J*first
            y = first_price-second_price
            x = second_price-third_price
            if not y.is_zero_matrix:
                fitted_c = (delta.dot(base*x)-y.dot(base*y))/delta.dot(base*y)
                assert fitted_c == c
                inferred = y/(1-fitted_c)
                copy_recovered += 1
            else:
                inferred = zeros(d, 1)
            assert 1-delta.dot(base*delta)/u.dot(base*(delta-inferred)) == a
        # A different payoff on the first judgment, with depth d+1.
        z = first.applyfunc(lambda price: (price-1)**2)
        values = []
        for depth in range(d+1):
            values.append(center(b+S*z))
            z = fresh*z
        answer, rank = recover(values)
        maxrank = max(maxrank, rank)
        low_rank += rank < d-1
        graph = S*S.T
        paths = graph**(d-1)
        linked += int(all(v > 0 for v in paths))
        gap = (answer-center(b)).col_join(Matrix([0]))
        for i in range(d):
            for j in range(d):
                if paths[i, j]:
                    assert gap[i] == gap[j]
    return dict(outcomes=d, channels=n, connected=linked, nonzero_tests=answered,
                biased_when_copied=copied_fools, short_span=low_rank, maxrank=maxrank, copy_recovered=copy_recovered)


if __name__ == "__main__":
    signals = [(2, 0, 0), (0, 2, 0), (0, 0, 2)] + [(0, 1, 1), (1, 0, 1), (1, 1, 0)]
    assert len(set(signals)) == 6
    rows = [check(d, signals) for d in (2, 3)]
    with Path(sys.argv[1]).open("w", newline="", encoding="utf8") as f:
        writer = csv.DictWriter(f, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(Path(sys.argv[1]).read_text())
