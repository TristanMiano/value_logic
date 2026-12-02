"""Transmission schools reproduce in proportion to their own customers' earnings."""

import numpy as np

from funding_a_test import TestMarket
from lineage_receipts import constants


def offspring(z, base, k, fee, tag, mutation):
    values = (0., k*z*z/2-fee, k/2-fee-tag)
    choice = int(np.argmax(values))
    if choice == 1:
        mean = base + values[1]
        selected = z + k*z*(1-z*z)/mean
    else:
        selected = z
    return (1-2*mutation)*selected, ("decline", "pool", "name")[choice]


def trajectory(z, base, k, fee, tag, mutation, steps=1500):
    modes = set()
    for _ in range(steps):
        z, mode = offspring(z, base, k, fee, tag, mutation)
        assert -1-1e-12 <= z <= 1+1e-12
        modes.add(mode)
    return (1+z)/2, sorted(modes)


def main():
    _, k, base = constants(TestMarket())
    critical = k/(2*(base+k))
    print("marginal value of named service, maximum mutation for polarization", k/2, critical)
    for share in (.2,.4,.5,.6,.8,.98):
        for fee,tag in ((0,np.inf),(k/8,np.inf),(k/8,k/4),(k/8,0)):
            print("aligned share, fee/K, tag/K",share,fee/k,tag/k,
                  "after 1500 gen",trajectory(2*share-1,base,k,fee,tag,0))
    for fee,tag in ((0,np.inf),(k/8,k/4)):
        for mutation in (critical/4, critical*.9,critical*1.1):
            for share in (.55,.98):
                z, modes=trajectory(2*share-1,base,k,fee,tag,mutation,10_000)
                print("mutation, fee/K, tag/K, start, final aligned share",
                      mutation, fee/k,tag/k, share, z, modes)

if __name__ == "__main__":
    main()
