"""Public-coin archive design. Bound the optimum across every downstream fee."""

import argparse
from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path

import atlas
from numba import njit
import numpy as np
from scipy.optimize import linprog


SCALE = 10**11
MIX_SCALE = 10**8


@njit(cache=True)
def best_partition(cost, pop, K):
    """Min over partitions into exactly K nonempty message cells (integer costs)."""
    full = len(cost)-1
    count = pop[full]
    inf = np.int64(1<<60)
    last = cost.copy()
    last[0] = inf
    choices = np.zeros((K+1,full+1),np.int32)
    for k in range(2,K+1):
        nxt = np.full(full+1,inf,dtype=np.int64)
        for mask in range(1,full+1):
            if pop[mask]<k or pop[mask]>count-K+k:
                continue
            pivot = mask & -mask
            free = mask^pivot
            best,chosen = inf,0
            sub = free
            while True:
                leftover = free ^ sub
                if pop[leftover]>=k-1:
                    selected = pivot|sub
                    candidate = cost[selected]+last[leftover]
                    if candidate<best:
                        best,chosen = candidate,selected
                if sub==0:
                    break
                sub = (sub-1)&free
            nxt[mask] = best
            choices[k,mask] = chosen
        last = nxt
    cells = np.empty(K,np.int64)
    rest = full
    for k in range(K,1,-1):
        selected = choices[k,rest]
        cells[k-1] = selected
        rest ^= selected
    cells[0] = rest
    return last[full],cells


def factors(delta):
    # Interval for 1/(1+2 sqrt(delta(1-delta))) using directed integer arithmetic.
    x = delta*(1-delta)
    v = isqrt((x.numerator*SCALE**2)//x.denominator)
    if F(v*v,SCALE**2)==x:
        return (1/(1+2*F(v,SCALE)),)*2
    return 1/(1+2*F(v+1,SCALE)),1/(1+2*F(v,SCALE))


def probability_weights(x):
    v = np.maximum(0.,x)
    if v.sum()<1e-14:
        v = np.zeros_like(v)
        v[-1] = 1.
    v *= MIX_SCALE/v.sum()
    ints = np.floor(v).astype(np.int64)
    for j in np.argsort(-(v-ints))[:MIX_SCALE-ints.sum()]:
        ints[j] += 1
    return [F(int(z),MIX_SCALE) for z in ints]


class Alphabet:
    def __init__(self,m):
        self.m = m
        self.n = 1<<m
        self.deltas = sorted({F(j,k) for k in range(1,self.n+1) for j in range(1,1+k//2)})
        self.bounds = [factors(e) for e in self.deltas]
        count = 1<<self.n
        self.pop = np.array([s.bit_count() for s in range(count)],np.int32)
        patterns = [sum(1<<v for v in range(self.n) if (v>>i)&1) for i in range(m)]
        lookup = {}
        self.ident = np.zeros(count,np.int32)
        self.cost = []
        for s in range(count):
            size = s.bit_count()
            minority = []
            for col in patterns:
                yes = (s&col).bit_count()
                minority.append(min(yes,size-yes))
            sig = (size,*sorted(minority))
            if sig not in lookup:
                lookup[sig] = len(self.cost)
                self.cost.append([sum(min(e*size,b) for b in minority)/F(self.n*m) for e in self.deltas])
            self.ident[s] = lookup[sig]
        root = [(float(lo)+float(hi))/2 for lo,hi in self.bounds]
        self.numeric = np.array(self.cost,float)*root

    def losses(self,cells):
        return self.numeric[self.ident[list(cells)]].sum(axis=0)

    def lower(self,dual,k):
        coeff = [p*pair[0] for p,pair in zip(dual,self.bounds)]
        floor = [int(sum(a*b for a,b in zip(row,coeff))*SCALE) for row in self.cost]
        cost = np.array(floor,np.int64)[self.ident]
        value,_ = best_partition(cost,self.pop,k)
        return F(int(value),SCALE)

    def upper(self,weights,pool):
        total = [F(0)]*len(self.deltas)
        for p,cells in zip(weights,pool):
            if p:
                for s in cells:
                    total = [a+p*b for a,b in zip(total,self.cost[self.ident[s]])]
        return max(x*pair[1] for x,pair in zip(total,self.bounds))

    def solve(self,bits):
        k = 1<<bits
        # Equal contiguous cells reveal specified bits, before the public random permutation.
        pool = [tuple(sum(1<<j for j in range(i*self.n//k,(i+1)*self.n//k)) for i in range(k))]
        for _ in range(100):
            A = np.array([self.losses(c) for c in pool]).T
            problem = linprog([0.]*len(pool)+[1.], A_ub=np.column_stack((A,-np.ones(len(A)))),
                              b_ub=np.zeros(len(A)), A_eq=[[1.]*len(pool)+[0.]],b_eq=[1.],
                              bounds=[(0,None)]*(len(pool)+1),method="highs")
            assert problem.success
            dual = -problem.ineqlin.marginals
            proposal_cost = np.floor(np.maximum(0,self.numeric@dual)*SCALE).astype(np.int64)
            _,cells = best_partition(proposal_cost[self.ident],self.pop,k)
            candidate = tuple(sorted(map(int,cells)))
            if self.losses(candidate)@dual >= problem.fun-1e-9 or candidate in pool:
                break
            pool.append(candidate)
        else:
            raise RuntimeError("Pricing did not converge.")
        mix = probability_weights(problem.x[:-1])
        design = probability_weights(dual)
        lo,hi = self.lower(design,k),self.upper(mix,pool)
        assert lo<=hi and hi-lo<F(1,10**6)
        return dict(files=self.m,bits=bits,normalized_lower=str(lo),normalized_upper=str(hi),
                    lower=float(lo),upper=float(hi),priced_partitions=len(pool),
                    encoder=[{"probability":str(w),"cells":[list(j for j in range(self.n) if s&(1<<j)) for s in c]}
                             for w,c in zip(mix,pool) if w],
                    adverse_weights=[(str(d),str(w)) for d,w in zip(self.deltas,design) if w])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("flagged_codes.json"))
    args = parser.parse_args()
    out = []
    for m in (2,3,4):
        alpha = Alphabet(m)
        for b in range(m+1):
            row = alpha.solve(b)
            out.append(row)
            print(m,b,row["lower"],row["upper"],flush=True)
        args.output.write_text(json.dumps(dict(rows=out),indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
