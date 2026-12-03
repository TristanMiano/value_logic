"""Rational certificates over a continuum of elementary-rule populations."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np

from routing_without_a_legend import ring_panel, rule_counts
from workshop_records import files


def exact_price(table):
    # Evaluate repeated small integer polynomials once per distinct coefficient row.
    n, _, x = table.shape
    coeff, back = np.unique(table.transpose(0,2,1).reshape(-1,9), axis=0, return_inverse=True)
    back = back.reshape(n,x)
    coeff = coeff.astype(object)
    @lru_cache(None)
    def at(theta):
        j, d = theta.as_integer_ratio()
        weights = np.array([j**i * (d-j)**(8-i) for i in range(9)], dtype=object)
        signed = (coeff @ weights)[back]
        premium = np.maximum(signed,0).sum(axis=0) - np.maximum(signed.sum(axis=0),0)
        return F(int(np.maximum(25*premium - 2*d**8,0).sum()), 50*d**8*x)
    return at


def cover(functions, left, right, lipschitz):
    """Certify the joint strict negativity of a list of functions everywhere."""
    mid = (left+right)/2
    bound = max(f(mid) for f in functions) + lipschitz*(right-left)/2
    if bound < 0:
        return 1, bound
    if max(f(mid) for f in functions) >= 0:
        raise ValueError(f"Actual counterexample at {mid}")
    nl, bl = cover(functions, left, mid, lipschitz)
    nr, br = cover(functions, mid, right, lipschitz)
    return nl+nr, max(bl,br)


def main():
    _, levels, archive, _, _ = ring_panel()
    root = files("everyone wins")
    # Numbers refer to ranks one to seven under the uniform rule population.
    v = {i: exact_price(rule_counts(root[int(np.flatnonzero(archive[0]==i-1)[0])]))
         for i in range(1,8)}
    assert all(f(F(1,2)) == levels[i-1] for i,f in v.items())
    fee = F(67,1000)
    bounds = cover([lambda t:v[1](t)-fee, lambda t:v[3](t)-fee], F(0), F(1), 16)
    print("all densities, known fee: interval count, largest rational upper bound",
          bounds[0], bounds[1], float(bounds[1]))
    bounds = cover([lambda t:v[4](t)-v[6](t), lambda t:v[2](t)-v[6](t)],
                   F(3,10), F(7,10), 32)
    print("central densities, unknown fee: intervals and largest upper bound",
          bounds[0], bounds[1], float(bounds[1]))
    selected = {i for i,f in v.items() if f(F(4,5)) > F(1,100)}
    assert selected == {3,4,7}
    print("actual second compatible population: density 4/5, fee 1/100, selected ranks", sorted(selected))


if __name__ == "__main__":
    main()
