"""Exact bounded inspection blocks for a fresh notice about an old judgment."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, log, pi


@lru_cache(maxsize=None)
def block(upper, lower, s, power):
    """Return the first deadline giving the specified changed-state power."""
    healthy = {0: F(1)}
    changed = {0: F(1)}
    active = [healthy, changed]
    target_hit = [F(0), F(0)]
    expense = [F(0), F(0)]
    for deadline in range(1, 2000):
        for i, p in enumerate((1-s, s)):
            next_mass = {}
            for x, mass in active[i].items():
                expense[i] += mass
                if x+1 == upper:
                    target_hit[i] += mass*p
                else:
                    next_mass[x+1] = next_mass.get(x+1,F(0)) + mass*p
                if x-1 > -lower:
                    next_mass[x-1] = next_mass.get(x-1,F(0)) + mass*(1-p)
            active[i] = next_mass
        if target_hit[1] >= power:
            assert target_hit[1] == target_hit[0]*(s/(1-s))**upper
            assert expense[0] <= lower/(2*s-1)
            return deadline, target_hit, expense
    raise ArithmeticError("specified power not reached in bounded search")


def maximum_fee(hit, expense, correct_gain, false_loss):
    u,v = hit
    n0,n1 = expense
    return correct_gain*false_loss*(v-u)/(correct_gain*n0+false_loss*n1)


def best_gain(prior, fee, outcomes, expense, gain, loss):
    u,v = outcomes
    decision = prior*v*gain-(1-prior)*u*loss
    baseline = max(0, prior*gain-(1-prior)*loss)
    return decision-baseline-fee*((1-prior)*expense[0]+prior*expense[1])


def main():
    s, alpha, desired = F(3,4), .05, F(4,5)
    gain, loss = F(1), F(1,10)
    for j in (1, 10, 1000, 1000000):
        m = ceil(log(pi*pi*j*j/(6*alpha), float(s/(1-s))))
        H, hit, expense = block(m, 2, s, desired)
        price = maximum_fee(hit,expense,gain,loss)
        threshold = loss/(gain+loss)
        assert best_gain(threshold, price, hit, expense, gain, loss) == 0
        assert max(best_gain(F(i,1000), price, hit, expense,gain,loss) for i in range(1001)) <= 0
        print("block, upper, slots, false, power, healthy reads, changed reads, maximum unit fee",
              j, m, H, *[round(float(x),9) for x in [*hit,*expense,price]])
    # A wider block or changed endpoints can alter the numerical price while
    # the likelihood identity, healthy work bound, and scheduling proof persist.
    for m in range(1,17):
        for b in (1,2,3):
            block(m,b,s,F(3,5))


if __name__ == "__main__":
    main()
