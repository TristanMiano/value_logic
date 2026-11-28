"""Finite three-cube licenses at specified physical height and unit resolution."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from math import isqrt

from source_cache import read_source

TARGETS = range(1, 101)
GRIDS = range(1, 13)
HISTORICAL = {
    33: (8866128975287528, -8778405442862239, -2736111468807040),
    42: (-80538738812075974, 80435758145817515, 12602123297335631),
}


def rational(k):
    """Ryley's identity in the explicit form checked in Metamath (3cubeslem4)."""
    denom = 27*k*k + 9*k + 3
    return tuple(F(a, denom) for a in
                 (27*k**3-1, -27*k**3+9*k+1, 27*k*k+9*k))


def published():
    data = read_source("cubes_huisman_2016.txt",
                       "https://arxiv.org/src/1604.07746v1/anc/sumofthreecubes_20160426.txt",
                       "fd9c8eacec03da907b775fdce59836e0fe2d4391330fae0e54f6b977f7d90bdf")
    heights = {}
    count = 0
    for line in data.decode("ascii").splitlines():
        fields = line.split()
        if len(fields) != 4 or not fields[0].isdigit():
            continue
        k, *xyz = map(int, fields)
        assert sum(a**3 for a in xyz) == k
        count += 1
        h = max(map(abs,xyz))
        heights[k] = min(h, heights.get(k,h))
    # The deposited list explicitly omits cubes and twice cubes.
    for i in range(1, 11):
        for k in (i**3, 2*i**3):
            heights[k] = min(i, heights.get(k,i))
    unseen = [k for k in TARGETS if k%9 not in (4,5) and k not in heights]
    assert unseen == [33, 42]
    print("validated 2016 archived triples", count, "eligible first hundred missing", unseen)
    covered = set(heights) | set(HISTORICAL)
    assert all((k in covered) == (k%9 not in (4,5)) for k in TARGETS)


def receipt_moduli(k, xyz):
    bound = sum(abs(a)**3 for a in xyz) + abs(k)
    product, p = 1, 2**31-1
    primes = []
    while product <= bound:
        if all(p%d for d in range(3, isqrt(p)+1, 2)):
            assert (sum(pow(a,3,p) for a in xyz)-k) % p == 0
            primes.append(p)
            product *= p
        p -= 2
    return primes


def on_grid(height, d):
    """Enumerate x <= y <= z with physical coordinates bounded by height."""
    limit = height*d
    divisor = d**3
    by_residue = defaultdict(list)
    cubes = [a**3 for a in range(-limit, limit+1)]
    for i, cube in enumerate(cubes):
        by_residue[cube % divisor].append((cube, i-limit))
    result = {}
    for xi, x3 in enumerate(cubes):
        for yi in range(xi, len(cubes)):
            y3 = cubes[yi]
            pair = x3+y3
            if pair+y3 > TARGETS[-1]*divisor:
                break
            group = by_residue.get((-pair) % divisor, ())
            lo = max(y3, divisor-pair)
            hi = TARGETS[-1]*divisor-pair
            first = bisect_left(group, (lo, -limit-1))
            last = bisect_right(group, (hi, limit+1))
            for z3, z in group[first:last]:
                k = (pair+z3)//divisor
                triple = (xi-limit, yi-limit, z)
                # Keep a reproducible representative, preferring small heights.
                if k not in result or max(map(abs, triple)) < max(map(abs, result[k])):
                    result[k] = triple
    assert all(k in TARGETS and sum(a**3 for a in xyz)==k*divisor for k,xyz in result.items())
    return result


def cheapest_reuse(by_grid):
    limit = lcm(*by_grid)
    denominators = defaultdict(set)
    for d, solutions in by_grid.items():
        for k, xyz in solutions.items():
            denominators[k].add(d // gcd(d, *xyz))
    return next(q for q in range(1, limit+1)
                if limit % q == 0 and all(any(q%d==0 for d in ds) for ds in denominators.values()))


def direct_small(height, d):
    nums = range(-height*d, height*d+1)
    return {n for x in nums for y in nums for z in nums
            if (s := x**3+y**3+z**3) % d**3 == 0 and (n := s // d**3) in TARGETS}


def common_or_optional(by_grid, height):
    target = set(TARGETS)
    for size in range(1, len(by_grid) + 1):
        menus = [choice for choice in combinations(by_grid, size)
                 if set().union(*(by_grid[d].keys() for d in choice)) == target]
        if menus:
            break
    print("smallest prefiled menu; examples", size, len(menus), menus[:8])
    # The first search caps grid denominators. Test whether extra denominators
    # produce entirely new receipts below the cost of converting the old ones.
    # Targets 4 and 5 force 3 | d even without a bound on coordinate magnitude.
    for d in range(3, cheapest_reuse(by_grid)+1, 3):
        receipts = by_grid[d] if d in by_grid else on_grid(height, d)
        if set(receipts) == target:
            hardest = max(max(map(abs, xyz)) for xyz in receipts.values())
            tied = [k for k,xyz in receipts.items() if max(map(abs,xyz)) == hardest]
            print("least unrestricted common grid denominator", d,
                  "least max coordinate needed at this grid", F(hardest,d),
                  "limiting targets", sorted(tied))
            return
    raise AssertionError("The old denominator construction must still work.")


def main():
    published()
    for d in range(1, 5):
        assert set(on_grid(2, d)) == direct_small(2, d)
    for den in range(1, 12):
        for num in range(-100, 101):
            k = F(num, den)
            assert sum(a**3 for a in rational(k)) == k
    print("integral public certificates: target, max input bits, max cube bits, 31-bit moduli")
    for k, xyz in HISTORICAL.items():
        assert sum(a**3 for a in xyz)==k
        print(k, max(abs(a).bit_length() for a in xyz), max(abs(a**3).bit_length() for a in xyz),
              len(receipt_moduli(k, xyz)))
    print("integer-only height, certified positive/negative, unresolved and two added receipts")
    ruled_out = {k for k in TARGETS if k%9 in {4, 5}}
    for height in (1, 4, 16, 64, 256, 1024):
        found = on_grid(height,1)
        assert not (set(found) & ruled_out or set(found) & set(HISTORICAL))
        print(height,len(found),len(ruled_out),len(TARGETS)-len(found)-len(ruled_out),
              len(set(found)|set(HISTORICAL)))
    for height in (10, 30, 100):
        by_grid = {d:on_grid(height,d) for d in GRIDS}
        counts = {d:len(v) for d,v in by_grid.items()}
        union = set().union(*(set(v) for v in by_grid.values()))
        feasible = {k:[d for d in GRIDS if k in by_grid[d]] for k in TARGETS}
        best = [d for d in GRIDS if counts[d]==max(counts.values())]
        print("height",height,"grid coverage",counts,"best",best,"union",len(union),
              "smallest common denominator reusing known receipts",cheapest_reuse(by_grid))
        print("on integer-blocked targets, recovered",len(union & ruled_out))
        print("33, 42 least grid and numerator witnesses",
              [(k,d,by_grid[d][k]) for k in HISTORICAL for d in feasible[k][:1]])
        assert all(d%3==0 for k in ruled_out for d in feasible[k])
        common_or_optional(by_grid, height)


if __name__ == "__main__":
    main()
