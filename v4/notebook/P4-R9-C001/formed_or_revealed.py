"""Identical passive histories, informative forced exposure, exact budget comparisons."""

from collections import defaultdict
from fractions import Fraction as F
from math import comb, prod


def rising(start, n):
    return prod(range(start, start+n))


def count_law(a, b, m):
    return [F(comb(m,k)*rising(a,k)*rising(b,m-k), rising(a+b,m)) for k in range(m+1)]


def diagnostic(a, b, forced, free, people):
    """Bayes accuracy, with equal prior over two mechanisms shared across new holders."""
    fixed = count_law(a, b, free)
    formed = count_law(a+forced, b, free)
    ratios = [p/q for p, q in zip(formed, fixed)]
    common = {F(1): F(1)}
    for _ in range(people):
        updated = defaultdict(F)
        for ratio, mass in common.items():
            for fresh, weight in zip(ratios, fixed):
                updated[ratio*fresh] += mass*weight
        common = updated
    assert sum(common.values()) == 1
    return sum(mass*max(1,ratio) for ratio,mass in common.items())/2


def beta_cdf(x, a, b):
    return sum(comb(a+b-1,j) * x**j * (1-x)**(a+b-1-j) for j in range(a, a+b))


def infinite_single(a, b, forced):
    ratio = F(rising(a,forced), rising(a+b,forced))
    crossing = float(ratio)**(1/forced)
    return (1 + beta_cdf(crossing,a,b)-beta_cdf(crossing,a+forced,b))/2


def schedule(budget, setup, cap):
    designs = []
    for forced in range(1, min(cap, budget-setup-1)+1):
        for free in range(1, budget-forced-setup+1):
            people = budget // (forced + free + setup)
            acc = diagnostic(2, 2, forced, free, people)
            designs.append((acc, forced, free, people))
    return sorted(designs, reverse=True)


def value_of_a_fresh_record(fallback):
    # Fulfilling a red order earns one iff a new person wants red after 4 assigned exposures.
    models = [F(1,2), F(3,4)]
    blind = max(fallback, sum(models)/2)
    measured = 0
    for red in (False, True):
        likelihood = [p if red else 1-p for p in models]
        total = sum(likelihood)
        estimated = sum(p*l for p,l in zip(models,likelihood))/total
        measured += total/2 * max(fallback, estimated)
    perfect = sum(max(fallback,p) for p in models)/2
    return blind, measured-blind, perfect-blind


def paired(a, b, forced):
    """One red-exposed and one blue-exposed sibling with a common baseline propensity."""
    mean = F(a, a+b)
    square = F(a*(a+1), (a+b)*(a+b+1))
    inherited = F(a+b, a+b+forced)
    # P(red in both) = E[(inherited*p + 1-inherited)*inherited*p].
    both = inherited**2*square + (1-inherited)*inherited*mean
    plus = inherited*mean + 1-inherited - both
    minus = inherited*mean - both
    return plus, 1-plus-minus, minus


if __name__ == "__main__":
    print("voluntary free histories indistinguishable",diagnostic(2,2,0,12,2))
    assert diagnostic(2,2,0,12,2) == F(1,2)
    for m in (1, 4, 10, 20, 50):
        print("4 assigned red, free trials",m,"accuracy",float(diagnostic(2,2,4,m,1)))
    print("limit of the infinite future of one holder",infinite_single(2,2,4))
    for cap,setup in ((24,0),(4,0),(4,2),(4,6)):
        acc,n,m,people=schedule(24,setup,cap)[0]
        print("uniform schedule with 24 units: cap, setup, assigned, free, people, accuracy",
              cap,setup,n,m,people,float(acc))
    print("supply value without audit / one observed choice gain / perfect mechanism gain",
          value_of_a_fresh_record(F(3,5)))
    print("paired red-first minus blue-first: positive, tied, negative",
          paired(2,2,0), paired(2,2,4))
    for t in (100, 100000):
        contrasts = [.5*prod(1 - rule(i)/(8+i) for i in range(1,t+1))
                     for rule in (lambda i: .10, lambda i: 1/i)]
        print("new habitat, time / constant and fading influence", t, contrasts)
    assert 1-beta_cdf(.5,6,2) == 15/16
    # Actual purchase under the fixed-taste model at half the unit stake.
    # Integrate (x-.5)*6x(1-x) from .5 to 1; population mean is zero under the forming model.
    def integral(x):
        return -F(3,2)*x**4+3*x**3-F(3,2)*x**2
    assert integral(F(1))-integral(F(1,2)) == F(3,32)
