"""How many positively verified exercises identify a school in a finite roster?"""

from functools import cache
from itertools import combinations

from pell_handoffs import accepts_prime
from positive_pell import field_bank, primes


def market(upper=521):
    bank = field_bank()
    ids = [d for d,_ in bank]
    ps = [q for q in primes(upper) if q%4==1]
    approved = {q:sum(1<<i for i,(d,unit) in enumerate(bank) if accepts_prime(d,unit,q)) for q in ps}
    return ids, approved


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def exclusions(target, approved, total):
    all_fields = (1<<total)-1
    return {q:all_fields^given for q,given in approved.items() if given & (1<<target)}


def greedy(remaining, cover):
    used=[]
    while remaining:
        q = max(cover,key=lambda j:(cover[j]&remaining).bit_count())
        if not cover[q] & remaining:
            raise ValueError("The positive observations cannot identify the target.")
        used.append(q)
        remaining &= ~cover[q]
    return tuple(used)


def minimum(remaining, cover, upper):
    """Branch on a rival that at least one receipt must eliminate, with iterative depth."""
    reduced = {q:s for q,s in cover.items() if s and not any(
        s & ~t == 0 and (t!=s or k<q) for k,t in cover.items())}
    options = {i:tuple(q for q,s in reduced.items() if s&(1<<i)) for i in indices(remaining)}
    @cache
    def solve(left,depth):
        if not left:
            return ()
        if depth==0 or max((left&s).bit_count() for s in reduced.values())*depth < left.bit_count():
            return None
        pivot = min(indices(left),key=lambda i:len(options[i]))
        trials = sorted(options[pivot], key=lambda q:-(left&reduced[q]).bit_count())
        for q in trials:
            suffix = solve(left & ~reduced[q],depth-1)
            if suffix is not None:
                return (q,)+suffix
        return None
    for budget in range(1,len(upper)+1):
        answer=solve(remaining,budget)
        if answer is not None:
            return answer
    raise AssertionError("Greedy witness should be feasible.")


def survivors(approved, qs, total):
    kept = (1<<total)-1
    for q in qs:
        kept &= approved[q]
    return kept


def main():
    ids,approved = market()
    n=len(ids)
    sizes=[]
    for i in range(n):
        rivals=((1<<n)-1) ^ (1<<i)
        signs=exclusions(i,approved,n)
        taught=greedy(rivals,signs)
        assert survivors(approved,taught,n)==1<<i
        sizes.append(len(taught))
    print("greedy signed receipts across all fields, min/mean/max",min(sizes),sum(sizes)/n,max(sizes))
    for d in (2,5,2122,3361):
        i=ids.index(d)
        rivals=((1<<n)-1) ^ (1<<i)
        signs=exclusions(i,approved,n)
        taught=minimum(rivals,signs,greedy(rivals,signs))
        assert survivors(approved,taught,n)==1<<i
        for missing in taught:
            assert survivors(approved,[q for q in taught if q!=missing],n) != 1<<i
        # Could two other suppliers jointly file every one of these positive receipts?
        own=[sum(1<<j for j,q in enumerate(taught) if approved[q]&(1<<k)) for k in range(n)]
        all_tests=(1<<len(taught))-1
        pair=next(((ids[a],ids[b]) for a,b in combinations(range(n),2)
                   if i not in (a,b) and own[a]|own[b]==all_tests),None)
        print("target",d,"minimum number",len(taught),"one demonstrating list",taught,
              "two other suppliers with collective coverage",pair)


if __name__ == "__main__":
    main()
