"""Can one composite exercise authenticate a mathematical supplier against a panel?"""

from functools import reduce
from math import gcd, log, log2, prod

from pell_demonstrations import exclusions, greedy, indices, market
from pell_handoffs import projective_order
from positive_pell import field_bank


def least_product(rivals, cover):
    """Exact set-cover search for minimum integer c, with primes restricted to the panel."""
    cover = {q: s & rivals for q, s in cover.items()}
    cover = {q: s for q, s in cover.items() if s and not any(
        r < q and s & ~t == 0 for r, t in cover.items())}
    choices = {i: tuple(q for q, s in cover.items() if (s >> i) & 1) for i in indices(rivals)}
    ordered = sorted(choices, key=lambda i: (len(choices[i]), i))
    incumbent = greedy(rivals, cover)
    best = prod(incumbent)
    cheapest_seen = {}
    calls = 0

    def visit(left, so_far, file):
        nonlocal best, incumbent, calls
        calls += 1
        if not left:
            if so_far < best:
                best, incumbent = so_far, file
            return
        if so_far >= cheapest_seen.get(left, best):
            return
        cheapest_seen[left] = so_far
        # Disjoint lists of options impose independent prime costs.
        used = set()
        bound = so_far
        pivot = None
        for i in ordered:
            if not (left >> i) & 1:
                continue
            options = choices[i]
            if pivot is None:
                pivot = options
            if used.isdisjoint(options):
                bound *= min(options)
                if bound >= best:
                    return
                used.update(options)
        for q in sorted(pivot, key=lambda q: -(cover[q] & left).bit_count()/log(q)):
            visit(left & ~cover[q], so_far*q, file+(q,))

    visit(rivals, 1, ())
    assert prod(incumbent) == best
    return best, tuple(sorted(incumbent)), calls


def admissions(contracts, approvals):
    return reduce(int.__and__, (approvals[q] for q in contracts))


def main():
    ids, approvals = market()
    units = dict(field_bank())
    for d in (2, 5, 2122, 3361):
        i = ids.index(d)
        rivals = ((1 << len(ids))-1) ^ (1 << i)
        c, qs, calls = least_product(rivals, exclusions(i, approvals, len(ids)))
        assert admissions(qs, approvals) == 1 << i
        unit = units[d]
        t = projective_order(d, unit, c)
        assert t % 2 and all(gcd(c, q*q) == q for q in qs)
        # For odd t, Y_t=(epsilon^t+epsilon^-t)/(2*sqrt(d)). At these sizes the
        # second summand is negligible. Exact modulo tests above determine existence.
        log_y = t * log2(unit[0] + unit[1]*d**.5) - log2(2*d**.5) - log2(c)
        print("target, minimum composite within panel, factors, branches", d, c, qs, calls)
        print("input bits, first exponent, approximate first solution denominator bits",
              c.bit_length(), t, f"{log_y:.6g}")
    # One conceivably collaborative exam and the ownership condition.
    # The coordinator allocates factors to two outsiders; neither can finish the whole exercise.
    target = ids.index(2)
    composite, qs, _ = least_product(((1 << len(ids))-1) ^ (1 << target),
                                     exclusions(target, approvals, len(ids)))
    for i in range(len(ids)):
        for j in range(i+1, len(ids)):
            if target in (i, j):
                continue
            a = tuple(q for q in qs if approvals[q] & (1 << i))
            b = tuple(q for q in qs if q not in a)
            if a and b and all(approvals[q] & (1 << j) for q in b):
                print("two suppliers for pieces of the least composite", composite,
                      ids[i], a, ids[j], b)
                return
    raise AssertionError("Expected this finite list to admit a pooled substitute.")


if __name__ == "__main__":
    main()
