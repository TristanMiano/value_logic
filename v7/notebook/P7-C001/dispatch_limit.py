"""Idealized large-sample predictions for two counterfactual dispatch institutions."""
import sys
import itertools
from collections import defaultdict
from pathlib import Path

N=8
K=2


def pmf(n):
    law={(0,0):1}
    for i in range(n):
        after=defaultdict(int)
        for c,f in law:
            for (a,h),(b,l) in itertools.product(((-1,0),(0,1),(0,1),(1,0)),repeat=2):
                after[c+a-b,f+h-l]+=law[c,f]
        law=after
    assert sum(law.values())==16**n
    return {k:v/16**n for k,v in law.items()}


def ideal(public=K,n=N):
    visible=pmf(public)
    hidden=pmf(n-public)
    for t in (1,-1):
        for buyer in (1,-1):
            for judge in ("mid","priority"):
                decoder=defaultdict(float)
                force=reference=center=flex=0.
                for (u,v),p in visible.items():
                    obs=buyer*u+(1 if buyer==1 else t)*v
                    reference+=p*abs(obs)/(2*n)
                    for (i,j),q in hidden.items():
                        c=u+i
                        f=v+j
                        d=buyer*c+(1 if buyer==1 else t)*f
                        a=c+(judge=="priority")*f
                        for s in ((1,) if a>0 else (-1,) if a<0 else (1,-1)):
                            w=p*q/(2*n*(1+(a==0)))
                            decoder[obs,s]+=w*d
                            force+=w*d*s
                            center+=w*c*s
                            flex+=w*f*s
                best=sum(map(abs,decoder.values()))
                yield dict(public=public,t=t,buyer=buyer,judge=judge,
                           base=reference,free=best-reference,bound=force-reference,
                           invert=-force-reference,c=center,f=flex,
                           cutoff_01=(best-reference-.01)/(best-force) if best>force else None)


if __name__=="__main__":
    import csv
    rows=[r for k in (0,2) for r in ideal(k)]
    with (Path(sys.argv[1])/"ideal.csv").open("w",newline="") as out:
        w=csv.DictWriter(out,fieldnames=tuple(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
