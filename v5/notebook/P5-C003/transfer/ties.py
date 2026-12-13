"""Exhaust every tie and decision interval of the table splicing rule."""
import sys
from curves import *


def wins(seq):
    top=max(seq)
    return set(i for i,z in enumerate(seq) if z==top)


def local(f,q,grid):
    counts=[ZERO]*4
    bad=None
    err=ZERO
    for l,h in zip(grid,grid[1:]):
        lines=[]
        for i,p in enumerate(q):
            y,z=price(p,l),price(p,h)
            d=(z-y)/(h-l)
            lines.append((y-l*d,d,i))
        c=sorted({l,h}|{a for a,*_ in hull(lines) if l<a<h}|
                 {a for a in cuts(q+[f]) if l<a<h})
        for t in sorted(c+[(a+b)/2 for a,b in zip(c,c[1:])]):
            est=[x+t*d for x,d,i in lines]
            actual=[price(v,t) for v in q]
            op=wins(actual)
            sp=wins(est)
            gap=max(actual)-min(actual[j] for j in sp)
            err=max(err,max(est)-max(actual))
            if gap>counts[0]:
                bad=t,op,sp
            counts[0]=max(counts[0],gap)
            counts[1]=max(counts[1],int(bool(op-sp)))
            counts[2]=max(counts[2],max(u-v for u,v in zip(est,actual)))
            counts[3]=max(counts[3],max(est)-max(actual))
    return counts,bad


def verify_all(game,grid):
    vals=[local(f,q,grid) for f,q in zip(game.f,game.q)]
    print(game.g.name,tuple(map(str,grid)),[(sum(t>0 for t in v),str(max(v)))
          for v in zip(*(z[0] for z in vals))],flush=True)
    wit=next(((i,z[1]) for i,z in enumerate(vals) if z[0][0]),None)
    if wit:
        i,b=wit
        print("witness",i,game.g.states[i],b,flush=True)


if __name__=="__main__":
    for name in sys.argv[1:] or BOARDS:
        g=Exact(name)
        for grid in (FULL,TRIPLE,(ZERO,F(49,100),ONE),(ZERO,F(51,100),ONE)):
            verify_all(g,grid)
