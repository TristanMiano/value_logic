"""Price a changed offer to fully competent buyers who face the same old service."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np

from routing_from_reservations import PAIRS, ring_panel


def main():
    starts, v, archive, graph, _ = ring_panel()
    sizes = [int((archive[0] >= k).sum()) for k in range(7)]
    # Perfectly informed buyers purchase at equality; prices just below work in a strict market.
    for c in (F(0),F(1,25),F(3,50),F(7,100),F(9,100)):
        revenues=[(x-c)*s for x,s in zip(v,sizes)]
        ordinary=max([F(0),*revenues])
        useful=max(revenues[1:-1])
        print("cost, optimal constant tariff rank (0=close), loss for full geometry of 35",
              float(c),receipts_rank(ordinary,revenues),float(ordinary-useful))
    high = archive==6
    subset = (high==high[0]).all(axis=1)
    hypotheses = archive[subset]
    edges = graph[subset]
    assert len(hypotheses)==3 and all(np.sum(edges,axis=0)==1)
    def best(kset,c,request=None):
        """Minimum expected revenue foregone for all wires or for a named edge."""
        perfect=v[-1]-c
        @lru_cache(None)
        def solve(group):
            if len(group)==1 or (request is not None and len({edges[i,request] for i in group})==1):
                return F(0),F(0),None
            candidates=[]
            for ix,h in enumerate(starts):
                for k in range(7):
                    yes=tuple(i for i in group if hypotheses[i,ix]>=k)
                    no=tuple(i for i in group if i not in yes)
                    if not yes or not no:
                        continue
                    prob=F(len(yes),len(group))
                    cost=perfect-prob*(v[k]-c)
                    a,an,_=solve(yes)
                    b,bn,_=solve(no)
                    candidates.append((cost+prob*a+(1-prob)*b,1+prob*an+(1-prob)*bn,(h,k+1)))
            return min(candidates)
        return solve(kset)
    for c in (F(0),F(1,25),F(7,100)):
        full,nfull,first = best((0,1,2),c)
        targeted=[best((0,1,2),c,j) for j in range(21)]
        print("cost, full expected loss, mean offers, opening mask and rank",float(c),float(full),float(nfull),first)
        print("named requests: range of costs / mean number of offers",
              float(min(v[0] for v in targeted)),float(max(v[0] for v in targeted)),
              float(sum((v[1] for v in targeted),F(0))/21))
        if c==F(7,100):
            j=PAIRS.index((0,1))
            cost,reads,(h,rank)=targeted[j]
            col=starts.index(h)
            bids=hypotheses[:,col]>=rank-1
            assert np.array_equal(bids,edges[:,j]) and reads==1
            assert cost==F(11171,1209600)
            print("named edge (0,1), old lit sockets, price rank, ranks in the three possible rings",
                  [k for k in range(7) if h>>k&1],rank,(hypotheses[:,col]+1).tolist())
        first_loss=[]
        for h in range(len(starts)):
            for k in range(7):
                n=sum(hypotheses[:,h]>=k)
                if n in (1,2):
                    first_loss.append((v[-1]-c-F(int(n),3)*(v[k]-c),h,k+1))
        print("least expensive first split", min(first_loss)[0],float(min(first_loss)[0]))


def receipts_rank(top,revenues):
    return revenues.index(top)+1 if top in revenues else 0


if __name__=="__main__":
    main()
