"""Exact chain coverage for transferring one recommended move per objective."""
from itertools import combinations,permutations

ORDERS=list(permutations(range(5)))
DESIGN="""01234 01423 02413 03124 03241 04312 10342 12043 12304 13420 14032
14203 20134 20341 21430 23140 24013 24301 30412 31042 31204 32014 32401
34120 40123 40231 41320 42130 43021 43102 43210"""
OFFER=[tuple(map(int,s)) for s in DESIGN.split()]


def cover(order,size):
    sets=[sum(1<<j for j in order[:i]) for i in range(1,5)]
    return frozenset(combinations(sets,size))


def even(order):
    return sum(a>b for a,b in combinations(order,2))%2==0


def thirty():
    # Every two-prefix chain is covered by four or six orders.
    # Using just thirty orders forces the former to be covered exactly once.
    rows=[cover(o,2) for o in ORDERS]
    needed=frozenset.union(*rows)
    assert len(needed)==150
    options={q:frozenset(i for i,v in enumerate(rows) if q in v) for q in needed}
    assert {len(x) for x in options.values()}=={4,6}
    restricted={q for q in needed if len(options[q])==4}
    assert len(restricted)==90
    assert all(len(restricted & s)==3 for s in rows)
    conflict=[frozenset(i for i,t in enumerate(rows) if restricted & s & t) for s in rows]

    def extend(missing,offered):
        if not missing:
            return True
        # Cover the outstanding question with fewest remaining choices.
        # Try every way to do it, dropping only provably conflicting offers.
        candidates=min((offered & options[q] for q in sorted(missing)),key=len)
        return any(extend(missing-rows[i],offered-conflict[i]) for i in sorted(candidates))

    # By renaming outcomes one of the thirty can always be 01234.
    assert ORDERS[0]==tuple(range(5))
    assert not extend(needed-rows[0],set(range(120))-conflict[0])
    assert len(set(OFFER))==31 and set(OFFER)<=set(ORDERS)
    assert frozenset.union(*(cover(o,2) for o in OFFER))==needed


def main():
    thirty()
    for level,chosen in [(3,[o for o in ORDERS if even(o)]),(4,ORDERS)]:
        rows=[cover(o,level) for o in ORDERS]
        target=frozenset.union(*rows)
        available=[cover(o,level) for o in chosen]
        assert len(available)*len(available[0])==len(target)
        assert frozenset.union(*available)==target
    print('All 150 pairs of prefixes require 31 policies. Three and four prefixes need 60 and 120.')


if __name__=='__main__':
    main()
