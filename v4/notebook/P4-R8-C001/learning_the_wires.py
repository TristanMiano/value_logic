"""Can an apprentice learn the reservation cash needed to discover the old wiring?"""
import argparse
from collections import Counter
from fractions import Fraction as F

import numpy as np

from routing_from_reservations import ring_panel
from workshop_records import files, lamps


def profit_atoms(root):
    """Cents on a unit outside ticket; receipt difference, and independent comparison."""
    y = lamps().astype(int)
    sign = 2*y-1
    ordinary_buy = sign.sum(axis=0)>0
    full_buy = np.zeros_like(y,dtype=bool)
    gain = np.maximum(sign.sum(axis=0),0)*(-1)
    for _, group in root.boards:
        ids = list(group)
        summed = sign[ids].sum(axis=0)
        gain += np.maximum(summed,0)
        full_buy[ids] = summed>0
    opened = 25*gain > 2*len(y)   # unopened vs option: gain/(2*256) exceeds 1/25
    base = 50*sign*ordinary_buy
    optional = 50*sign*np.where(opened,full_buy,ordinary_buy)-4*opened
    paired = Counter((optional-base).ravel().tolist())
    solo_a,solo_b = Counter(optional.ravel().tolist()),Counter(base.ravel().tolist())
    separate = Counter()
    for a,n in solo_a.items():
        for b,m in solo_b.items():
            separate[a-b] += n*m
    out=[]
    for bank in (paired,separate):
        cents = np.array(sorted(bank))
        freq = np.array([bank[k] for k in cents],dtype=float)/sum(bank.values())
        out.append((cents,freq))
    return out


def decoder(codes, graphs, observed):
    template = np.ascontiguousarray(codes.T,dtype=np.float32)
    cardinality = codes.sum(axis=1)
    graph = graphs.astype(np.float32)
    answer = []
    for start in range(0,len(observed),128):
        obs = np.ascontiguousarray(observed[start:start+128],dtype=np.float32)
        d = obs.sum(axis=1)[:,None]+cardinality[None,:]-2*(obs@template)
        closest = (d == d.min(axis=1,keepdims=True)).astype(np.float32)
        mass = closest/closest.sum(axis=1,keepdims=True)
        votes = mass@graph
        buy = np.where(abs(votes-.5)<1e-6,.5,votes>.5)
        income = ((graph[0]-.5)*buy).mean(axis=1)
        answer.extend(zip(mass[:,0],income))
    result=np.array(answer)
    return result.mean(axis=0), result.std(axis=0,ddof=1)/np.sqrt(len(result))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--trials',type=int,default=2048)
    args=parser.parse_args()
    _, levels, archive, graphs, _ = ring_panel()
    roots = files("everyone wins")
    ranks = archive[0]
    laws = [profit_atoms(roots[int(np.flatnonzero(ranks==i)[0])]) for i in range(7)]
    fees = [(a+b)/2 for a,b in zip(levels,levels[1:])]+[F(67,1000)]
    for name,j in [('paired',0),('independent',1)]:
        rng=np.random.default_rng(260802)
        print(name,'actual standard deviations on seven shapes',
              [round(float(np.sqrt((freq @ cents**2) -(freq @ cents)**2)/100),6)
               for cents,freq in [both[j] for both in laws]])
        for n in (128,1024,8192,65536):
            estimate=np.zeros((args.trials,len(ranks)))
            for g,arms in enumerate(laws):
                cents,freq=arms[j]
                assert abs(freq@cents/100-float(levels[g]))<1e-12
                count=np.count_nonzero(ranks==g)
                samples=rng.multinomial(n,freq,size=(args.trials,count))@cents
                estimate[:,ranks==g]=samples/(100*n)
            result=[]
            for fee in fees:
                exact = np.asarray([v>fee for v in levels])[archive]
                observed = estimate>float(fee)
                value, se = decoder(exact,graphs,observed)
                result.append((round(float(fee),5),*np.round(value,5),*np.round(se,5)))
            print(name,'visits per start',n,'(fee, recovery, delivery, two SEs)',
                  [tuple(map(float,r)) for r in result])


if __name__=="__main__":
    main()
