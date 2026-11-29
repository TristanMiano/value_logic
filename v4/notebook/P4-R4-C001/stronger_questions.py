"""Exact fixed-horizon comparison with a four-message feedback encoder."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd


def optimal(n, family, target):
    partitions = [(0,1),(0,2)]  # coordinates of (--,-+,+-,++)
    if family != "coordinates":
        partitions.append((0,3))  # the parity itself
    if family == "all":
        partitions.extend((i,) for i in range(4))
    groups = [set(part) for part in partitions]
    def normalize(w):
        offset=min(w)
        reduced=tuple(x-offset for x in w)
        if target=="full" and family in ("all","balanced"):
            reduced=tuple(sorted(reduced))
        return 3**offset,reduced
    @cache
    def loss(w,left):
        if left==0:
            a,b,c,d = (3**k for k in w)
            return a+b+c+d-max(a,b,c,d) if target=="full" else min(a+d,b+c)
        best=None
        for group in groups:
            total=0
            for order in (True,False):
                factor,next_w=normalize([k+int((i in group)==order) for i,k in enumerate(w)])
                total+=factor*loss(next_w,left-1)
            best=total if best is None else min(best,total)
        return best
    value=Q(loss((0,0,0,0),n),4**(n+1))
    loss.cache_clear()
    return value


def earlier_file(initial, n, unrestricted):
    allowed = [(0,1),(0,2)]
    if unrestricted:
        allowed.extend([(0,3),(0,),(1,),(2,),(3,)])
    @cache
    def err(w,left):
        if left==0:
            return sum(w)-max(w)
        costs=[]
        for part in allowed:
            paths=0
            for inside in (True,False):
                counts=tuple(v*(3 if (i in part)==inside else 1) for i,v in enumerate(w))
                factor=gcd(*counts)
                nxt=tuple(v//factor for v in counts)
                paths+=factor*err(tuple(sorted(nxt)) if unrestricted else nxt,left-1)
            costs.append(paths)
        return min(costs)
    answer=Q(err(tuple(initial),n),sum(initial)*4**n)
    err.cache_clear()
    return answer


if __name__=="__main__":
    for n in (2,4,6,8,10,12):
        for target in ("parity","full"):
            row=[optimal(n,family,target) for family in ("coordinates","balanced","all")]
            assert row==sorted(row,reverse=True)
            print(n,target,"error: coordinates, balanced, all",*[round(float(x),8) for x in row])
    for n in range(1,6):
        examples=[]
        for w in product(range(1,5),repeat=4):
            if w[0]!=1 or w[1]>w[2]:
                continue
            coord=earlier_file(w,n,False)
            free=earlier_file(w,n,True)
            if coord>free:
                examples.append((coord-free,w,coord,free))
        print('nonuniform priors: horizon, strict menu gains, largest witness',n,len(examples),max(examples,default=None))
