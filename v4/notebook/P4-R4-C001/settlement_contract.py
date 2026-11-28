"""Finite action bonuses for independently settled decisions. Run with Python and SciPy."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random


def build_contract(difference, rates, limit):
    """Return state shifts, action payments and bounded audited bonuses, or None."""
    states = len(difference[0])
    # A zero-length edge from a common source to every state fixes a gauge.
    potential = [Q(0)] * states
    for sweep in range(states):
        changed = False
        for row, rate in zip(difference, rates, strict=True):
            for start in range(states):
                for end in range(states):
                    bound = potential[start] + rate*limit + row[start] - row[end]
                    if potential[end] > bound:
                        potential[end] = bound
                        changed = True
        if not changed:
            break
    else:
        return None

    raw = [[value + shift for value, shift in zip(row, potential)] for row in difference]
    # A common subsidy can make every action's unconditional payment nonnegative.
    subsidy = -min(min(row) for row in raw)
    shift = [value + subsidy for value in potential]
    base = [min(row) + subsidy for row in raw]
    bonus = [[(entry-min(row))/rate if rate else Q(0) for entry in row]
             for row, rate in zip(raw, rates, strict=True)]
    for a, row in enumerate(difference):
        for s, entry in enumerate(row):
            assert 0 <= bonus[a][s] <= limit
            assert base[a] + rates[a]*bonus[a][s] == entry+shift[s]
    return shift, base, bonus


def homogeneous_limit(difference):
    """Worst mean directed cycle of state differences; enumerate simple cycles on small inputs."""
    states = len(difference[0])
    best = (Q(0), (0,))
    for length in range(2, states+1):
        for walk in permutations(range(states), length):
            if walk[0] != min(walk):
                continue
            weight = sum(max(row[end]-row[start] for row in difference)
                         for start, end in zip(walk, walk[1:]+walk[:1]))
            best = max(best, (Q(weight,length), walk))
    return best


def independent_lp(difference, rates):
    """Minimize the bonus cap directly over base payments and state shifts."""
    from scipy.optimize import linprog
    actions, states = len(rates), len(difference[0])
    lhs, rhs = [], []
    for a, row in enumerate(difference):
        for s, entry in enumerate(row):
            lower = [0.0]*(actions+states+1)
            lower[a], lower[actions+s] = 1.0, -1.0
            lhs.append(lower)
            rhs.append(float(entry))
            upper = [-v for v in lower]
            upper[-1] = -float(rates[a])
            lhs.append(upper)
            rhs.append(-float(entry))
    objective = [0.0]*(actions+states) + [1.0]
    bounds = [(None, None)]*(actions+states) + [(0,None)]
    result = linprog(objective, A_ub=lhs, b_ub=rhs, bounds=bounds, method="highs")
    return result.fun if result.success else None


def main():
    # Rows renewal/pass, columns good/bad. Inspector receives one even on a bad renewal.
    difference = [[Q(-4,5), Q(-9,5)], [Q(0), Q(0)]]
    for rates in ([Q(1,2),Q(1,2)], [Q(1),Q(0)], [Q(0),Q(1)]):
        print("rates, state shifts, base, bonuses",rates,build_contract(difference,rates,Q(1)))
        assert build_contract(difference, rates, Q(999,1000)) is None

    triangle = [[1,0,Q(1,2)], [Q(1,2),1,0], [0,Q(1,2),1]]
    for i,j in [(0,1),(1,2),(0,2)]:
        limit, _ = homogeneous_limit([[row[i],row[j]] for row in triangle])
        assert limit == Q(3,4)
    assert homogeneous_limit(triangle)[0] == 1
    print("three-state cycle and contract", homogeneous_limit(triangle),
          build_contract(triangle, [Q(1)]*3, Q(1)))

    random = Random(4821)
    trials = 0
    for actions in range(2,6):
        for states in range(2,6):
            for _ in range(12):
                matrix = [[Q(random.randrange(-8,9),4) for s in range(states)] for a in range(actions)]
                limit,_ = homogeneous_limit(matrix)
                ones = [Q(1)]*actions
                assert build_contract(matrix,ones,limit) is not None
                if limit:
                    assert build_contract(matrix,ones,limit-Q(1,100000)) is None
                assert abs(independent_lp(matrix, ones)-float(limit)) < 1e-8
                rates = [Q(random.randrange(5),4) for a in range(actions)]
                cap = Q(random.randrange(12),4)
                required = independent_lp(matrix,rates)
                feasible = required is not None and required < float(cap)+1e-8
                assert (build_contract(matrix,rates,cap) is not None) == feasible
                trials += 1
    print("exact homogeneous price and heterogeneous feasibility versus separate LP on matrices", trials)


if __name__ == "__main__":
    main()
