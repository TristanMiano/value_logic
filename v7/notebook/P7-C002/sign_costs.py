"""Exact switching paths. Integer scale shared by the two coordinates at each node."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys
from school import save


def action(rate, width):
    eta = F(rate, 1000)
    A, rho = 1 - eta*F(21, 10), 1 - eta/10
    assert 0 <= A < rho < 1
    den = 10000*width
    # Two pole distances. Start at K=(0,1).
    rules = {}
    for j in range(width+1):
        left = int(den*(rho-(rho-A)*j/width))
        right = int(den*(A+(rho-A)*j/width))
        add = int(den*(1-A)*j/width)
        carry = int(den*(1-A)*(width-j)/width)
        assert left+add <= den and right+carry <= den
        rules[j] = left, right, add, carry

    def move(z, j):
        x, y, d = z
        a, b, c, e = rules[j]
        return a*x+c*d, b*y+e*d, den*d
    return move


def best(rate, width):
    # If a prefix at equal cost has larger ell and smaller r, it can
    # replace another prefix in every extension. Remove dominated nodes.
    move = action(rate, width)
    sets = [[((0, 1, 1), ())]]
    k = 0
    while True:
        good = sets[k]
        diff, word = max((F(x-y, d), w) for (x, y, d), w in good)
        yield diff, word, len(good)
        if diff > 0:
            break
        k += 1
        cand = [(move(z,j), w+(j,)) for j in range(1, min(width,k)+1)
                for z,w in sets[k-j]]
        cand.sort(key=lambda node: (-F(node[0][0], node[0][2]),
                                      F(node[0][1], node[0][2])))
        good = []
        previous = F(2)
        for node in cand:
            x, y, d = node[0]
            if y*previous.denominator < d*previous.numerator:
                good.append(node)
                previous = F(y,d)
        sets.append(good)


def direct(rate, width, k):
    move = action(rate, width)
    def rec(z, k):
        if k == 0:
            return F(z[0]-z[1], z[2])
        return max(rec(move(z, j), k-j) for j in range(1, min(width, k)+1))
    return rec((0, 1, 1), k)


def inverse(rate, barrier):
    eta = F(rate,1000)
    a,r = 1-F(21,10)*eta, 1-eta/10
    k = 0
    while True:
        lo = 1-a**k-r**k
        hi = 1-a**(k+1)-r**(k+1)
        if hi >= barrier:
            return k+(barrier-lo)/(hi-lo)
        k += 1


def paths(widths):
    for rate in (125, 200, 250, 325, 400, 455):
        for width in widths:
            costs = list(best(rate, width))
            for k,(d,word,_) in enumerate(costs):
                if k <= 12:
                    assert direct(rate, width, k) == d
                # Independent replay in outcome and design weights, from K.
                B, eta = F(2,7), F(rate,1000)
                w, z = B/2, -B/2
                for j in word:
                    q = F(2*j,width)-1
                    w,z = (w+eta*(F(3,10)-F(11,10)*w-q*z),
                           z+eta*(q*(F(3,10)-w)-F(11,10)*z))
                assert 2*z/B == d
            for fee in (2, 8, 15, 23, 28):
                for out, thresh in (("K", 0), ("H", -F(7*fee,200))):
                    k = next(i for i,(d,_,_) in enumerate(costs) if d > thresh)
                    diff, word, size = costs[k]
                    T = inverse(rate, thresh)
                    assert k == (width*T)//1+1
                    assert list(word) == ([k%width] if k%width else []) + [width]*(k//width)
                    gap = min(thresh-t[0] for t in costs[:k])
                    yield dict(rate=rate/1000,batch=width,fee=fee/100,from_pole=out,
                               cost=k,threshold=float(T),witness=" ".join(map(str, word)),
                               ways_in_witness=product_counts(width, word),
                               prior_margin=float(gap),exit_margin=float(diff-thresh),
                               strict=int(gap > 0),nondominated=size)


def product_counts(n, w):
    count = 1
    for j in w:
        count *= comb(n,j)
    return count


if __name__ == "__main__":
    save(Path(sys.argv[1])/"sign_costs.csv", paths((1,2,4,8,16)))
