"""Exact classification and paid value with two hidden switches and fallible readings."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product

from parity_customers import exact


def named(n, sensor):
    mass = defaultdict(lambda:[F(0),F(0)])
    for a,b in product((0,1), repeat=2):
        sign = (a+b)%2
        for ids in product((0,1),repeat=n):
            for flips in product((0,1),repeat=n):
                y = tuple((a,b)[i]^noise for i,noise in zip(ids,flips))
                # Per-identity signed counts suffice; ordering and exact times carry no extra evidence.
                key = tuple(sum((1-2*v) for i,v in zip(ids,y) if i==j) for j in (0,1))
                errors=sum(flips)
                mass[key][sign] += F(1,4*2**n)*sensor**errors*(1-sensor)**(n-errors)
    advantage = sum(abs(a-b) for a,b in mass.values())
    value = sum((a-b)**2/(a+b) for a,b in mass.values() if a+b)/8
    return advantage,value


def main():
    for eta in (F(0),F(1,100),F(1,10)):
        for t in range(2,6):
            aa,va = exact(2,t,eta)
            an,vn = named(t,eta)
            assert (aa==an) == (eta==0 or t<=3)
            assert va<vn
            print("error, reads, anonymous/named accuracy, anonymous/named cash",
                  float(eta), t, float((1+aa)/2),float((1+an)/2),float(va),float(vn))


if __name__ == "__main__":
    main()
