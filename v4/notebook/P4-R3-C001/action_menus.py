"""Which intermediate reports can be replaced by occasionally reading the true state?"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random

from bell_prices import tables
from occupation_bridge import read_example


def normalized(rows):
    return [[F(int(x), int(sum(r))) for x in r] for r in rows]


def overlap(channel, states):
    return sum(min(channel[i][y] for i in states) for y in range(len(channel[0])))


def threshold(channel, k):
    states = min(combinations(range(len(channel)), min(k,len(channel))),
                 key=lambda s: (overlap(channel,s),s))
    return 1 - overlap(channel,states), states


def exhaust(channel, k):
    n, signals = len(channel), len(channel[0])
    most = F(0)
    for choices in product(range(k), repeat=signals):
        order = [[sum(channel[i][y] for y in range(signals) if choices[y]==a)
                  for a in range(k)] for i in range(n)]
        needed = 1 - overlap(order,range(n))
        most = max(most,needed)
        # Rebuild this table from an independent erasure and conditional policies.
        common = [min(row[a] for row in order) for a in range(k)]
        if 0 < needed < 1:
            blank = [z/(1-needed) for z in common]
            for row in order:
                seen = [(z-c)/needed for z,c in zip(row,common)]
                assert sum(seen)==1 and min(seen)>=0 and sum(blank)==1
                assert row==[(1-needed)*u+needed*v for u,v in zip(blank,seen)]
    assert most == threshold(channel, k)[0]
    return k**signals


def check():
    rng = Random(20261128)
    policies = 0
    for n in range(2,6):
        for labels in range(2,6):
            for _ in range(2):
                channel = normalized([[rng.randrange(1,9) for _ in range(labels)] for _ in range(n)])
                for k in range(2, min(n,4)+1):
                    policies += exhaust(channel,k)
    for n in range(2,10):
        for s in range(1,n):
            sets = list(combinations(range(n),s))
            channel = normalized([[int(i not in group) for group in sets] for i in range(n)])
            for k in range(2,n+1):
                expected = 1-F(comb(n-k,s),comb(n-1,s))
                assert threshold(channel,k)[0]==expected
    print("exhaustively checked report policies",policies)
    print("20 types, three excluded, reveal threshold at 2, 4, 5, 10 actions",
          [1-F(comb(20-k,3),comb(19,3)) for k in (2,4,5,10)])


def empirical():
    table,old_name,new_name,*_ = read_example()
    new = sorted({y for _,y in table})
    anchor = min(new,key=lambda y:(-sum(b==y for _,b in table),y))
    old = sorted(x for x,y in table if y==anchor)
    outcomes = sorted({y for x,y in table if x in old})
    channel = normalized([[table.get((x,y),0) for y in outcomes] for x in old])
    print("Census anchor",anchor,new_name[anchor],"codes",[(x,old_name[x]) for x in old])
    print("Census reveal thresholds",
          [(k,threshold(channel,k)[0]) for k in range(2,len(old)+1)])
    first, second = [normalized(tables(run)[0]) for run in (0,1)]
    print("Delft first versus later, data restricted to opposite-detector heralds")
    for k in (2,3,4):
        p,S = threshold(first,k)
        compare,other = threshold(second,k)
        choices = [min(S,key=lambda i:first[i][y]) for y in range(4)]
        later_loss = sum(second[i][y] for y,i in enumerate(choices))/4
        later_oracle = overlap(second,S)/4
        print("actions, first states, first/second thresholds, second states",k,S,
              f"{float(p):.7f}",f"{float(compare):.7f}",other)
        print("first unsafe-action rule; first tie versus later frozen vs later refit on same menu",
              choices,*(f"{float(a):.7f}" for a in ((1-p)/4,later_loss,later_oracle)))


if __name__ == "__main__":
    check()
    empirical()
