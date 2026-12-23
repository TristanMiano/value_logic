"""Reconstruct finite-horizon policy by integration over actual sale prices.
Run with python check_sight.py. Uses only the standard library.
"""
from itertools import product
from math import fsum


def sale(a, b, F=2.):
    """True expected earnings of a when b takes jobs with p below its cutoff."""
    incomes = []
    for m, g, em, eg in product((0.,1.), (0.,1.), (-.6,.6), (-.3,.3)):
        true = (1.-a)*m + a*g
        cutoff = (1.-b)*(m+em) + b*(g+eg)
        assert -F <= true <= F and -F <= cutoff <= F
        incomes.append((true*(cutoff+F) - .5*(cutoff**2-F**2))/(2*F))
    return fsum(incomes)/len(incomes)


def path(b, future):
    weights = [b]
    for slope, intercept in reversed(future):
        b = intercept + slope*b
        assert -1.e-10 <= b <= 1.+1.e-10
        weights.append(b)
    return weights


def objective(a, weights, discount):
    return fsum(discount**j*sale(a, b) for j,b in enumerate(weights))


def best(a, future, discount):
    # Two quadratic coefficients from three complete candidate continuations.
    left, mid, right = [objective(a,path(b,future),discount) for b in (0.,.5,1.)]
    quadratic = 2*(left + right - 2*mid)
    linear = right-left-quadratic
    assert quadratic < 0.
    return max(0.,min(1.,-linear/(2*quadratic)))


def check(n, discount):
    # Build the actual policy from endpoint optimizations, without assuming r.
    rules = []
    lam = .5/.95
    c = 1-lam
    B = 1.
    cumulative = 0.
    for t in range(1,n+1):
        previous = list(rules)
        bottom, top = (best(a, previous, discount) for a in (0.,1.))
        rules.append((top-bottom, bottom))
        h = 1.-c/B
        cumulative = 1./B + discount*cumulative
        for a in (0.,.3,.8,1.):
            chosen = best(a, previous, discount)
            assert abs(chosen-(bottom+(top-bottom)*a)) < 1.e-9
            assert abs(chosen-(.8+h*(a-.8))) < 1.e-9
            v = objective(a, path(chosen,previous), discount)
            scale = .95*(a-.8)**2/8.
            f = objective(a, [a]*t, discount)
            later = objective(a, path(a,previous), discount)
            assert abs((v-f)-scale*c*c*cumulative) < 1.e-9
            assert abs((v-later)-scale*c*c/B) < 1.e-9
        B = 1.+discount*h*h*B
    weights = path(rules[-1][1],rules[:-1])
    one = rules[0][1]
    # One zero-weight founder. The uncommitted near-sighted trajectory always
    # uses the same one-step policy for its next choice.
    start = 0.
    myopic = path(one,[rules[0]]*(n-1))
    base = objective(start,[start]*n,discount)
    later = objective(start,path(start,rules[:-1]),discount)
    gains = [objective(start, w, discount)-base for w in (myopic, weights, [one]*n)]
    loss = [j+1 for j,b in enumerate(weights) if sale(start,b) < sale(start,start)]
    print('n, discount', n, discount)
    print('One date: weight, improvement', one, sale(start,one)-sale(start,start))
    print('First and last chosen weights', weights[0], weights[-1])
    print('First private .30 purchase', next((j+1 for j,b in enumerate(weights) if b>.3), None))
    print('Dates worse for founder', loss)
    print('Discounted gains: myopic, foresight, commitment', *gains)
    print('Gain against delaying once', gains[1]+base-later)
    print('Premium for binding commitment', gains[2]-gains[1])


if __name__ == '__main__':
    check(40,.95)
    check(40,1.)
