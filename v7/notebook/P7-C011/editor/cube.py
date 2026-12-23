"""One-day graph extension. Exact decoder landscape with optimal dawn use."""
from itertools import product
from collections import Counter
from fractions import Fraction as F


def danger(g):
    # 12 * conditional loss for every target summed over all starts.
    adj=[tuple(g[i^k] for k in (1,2,4)) for i in range(8)]
    return sum(12//(1+adj[i].count(c)) for i in range(8) for c in range(4) if g[i]!=c)


def neighbors(g):
    for j in range(8):
        for c in range(4):
            if c!=g[j]:
                yield g[:j]+(c,)+g[j+1:]


def swaps(g):
    for i in range(8):
        for k in (1,2,4):
            j=i^k
            if i<j and g[i]!=g[j]:
                z=list(g)
                z[i],z[j]=g[j],g[i]
                yield tuple(z)


if __name__=="__main__":
    value={g:danger(g) for g in product(range(4),repeat=8)}
    best=min(value.values())
    peaks={g for g in value if value[g]==best}
    reached=set(peaks)
    pending=list(peaks)
    while pending:
        g=pending.pop()
        for other in neighbors(g):
            if other not in reached and value[other]>=value[g]:
                pending.append(other)
                reached.add(other)
    print("best",F(best,8*4*12),"codes",len(peaks))
    print("nonincreasing paths to best",len(reached),"/",len(value))
    print("blocked by scaled cost",Counter(value[g] for g in value if g not in reached))
    print("antipodal",all(g[i]==g[i^7] for g in peaks for i in range(4)))
    blocked=set(value)-reached
    print("minimum excess",Counter(min(value[z]-value[g] for z in neighbors(g))
                                   for g in blocked))
    print("one move to reachable",all(any(z in reached and value[z]==value[g]+4
                                          for z in neighbors(g)) for g in blocked))
    for _ in range(2):
        reached.update({g for g in blocked if any(z in reached and value[z]<value[g]
                                                   for z in swaps(g))})
        print("including adjacent swaps",len(reached))
