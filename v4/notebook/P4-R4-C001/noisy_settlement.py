"""Price noisy or dependent settlement records for a registered pair of decisions."""
from fractions import Fraction as Q
from itertools import product
from math import comb

import numpy as np
from scipy.optimize import linprog


def min_cap(target, channels, rates):
    """Minimum bonus cap; the fixed action transfer is unrestricted."""
    n = len(target)
    columns = [np.ones(n)]
    for sign, rate, channel in zip((1, -1), rates, channels):
        columns.extend(sign * rate * np.array(channel, dtype=float).T)
    matrix = np.column_stack(columns + [np.zeros(n)])
    variables = matrix.shape[1]
    inequalities = np.zeros((variables - 2, variables))
    for i, row in enumerate(inequalities, start=1):
        row[i], row[-1] = 1, -1
    answer = linprog(np.eye(variables)[-1], A_ub=inequalities,
                     b_ub=np.zeros(len(inequalities)), A_eq=matrix, b_eq=target,
                     bounds=[(None,None)] + [(0,None)]*(variables-1), method="highs")
    if answer.status == 2:
        return np.inf
    assert answer.success
    return answer.fun


def binomial_channel(m, shared=Q(0)):
    # With probability shared every reading copies one fair draw in the middle state.
    rows = []
    for p in (Q(0), Q(1,2), Q(1)):
        independent = [comb(m, k) * p**k * (1-p)**(m-k) for k in range(m+1)]
        repeated = [1-p] + [Q(0)]*(m-1) + [p]
        rows.append([(1-shared)*x + shared*y for x,y in zip(independent, repeated)])
    return rows


def middle_audit(cap, weight, limit):
    """Best start probability and finite maximum length, with early stopping."""
    choices = []
    for m in range(2, limit+1):
        power = 1-Q(2,2**m)
        q = 1/(cap*power)
        if q <= 1:
            cost = (1-weight)*m + weight*(3-Q(4,2**m))
            choices.append((q*cost, m, q))
    return min(choices)


def main():
    binary = [[.75,.25],[.25,.75]]
    assert abs(min_cap([0,1], [binary,binary], [1,1])-1) < 1e-9
    assert abs(min_cap([0,1], [binary,binary], [.5,.5])-2) < 1e-9
    for m, shared in product(range(1,10), (Q(0),Q(1,4),Q(3,4),Q(1))):
        channel = binomial_channel(m, shared)
        derived = (1-shared)*(1-Q(2,2**m))
        price = min_cap([0,1,0], [channel,[[1]]*3], [1,0])
        if derived:
            assert abs(price-float(1/derived)) < 1e-8
        else:
            assert np.isinf(price)
    for probability in (Q(0),Q(1,5),Q(3,4),Q(4,5),Q(19,20)):
        print("middle frequency; expected reads, max reads, start probability, cap 2",
              probability, middle_audit(Q(2), probability, 64))
    # Four potential-outcome states. A settlement of each action sees only its own outcome.
    states = list(product((0,1), repeat=2))
    channels = [[[1-s[a],s[a]] for s in states] for a in (0,1)]
    additive = [s[0]-s[1] for s in states]
    interaction = [s[0]*(1-s[1]) for s in states]
    assert min_cap(additive, channels, [1,1]) == 1
    assert np.isinf(min_cap(interaction, channels, [1,1]))
    both = np.eye(4)
    assert min_cap(interaction, [both,channels[1]], [1,0]) == 1
    print("36 partial-dependence prices and four binary/potential-outcome checks passed")


if __name__ == "__main__":
    main()
