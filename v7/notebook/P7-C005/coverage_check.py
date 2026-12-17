"""Independent finite test. Record each paired movement literally."""
from itertools import product
from pathlib import Path
import sys
from paths import state
from book import table


def effect(w,c):
    rows=[]
    for b in range(c):
        i,j=b,b+1
        for x in w:
            p,q=i+x,j+x
            i=min(c,max(p,0))
            j=min(c,max(q,0))
            if i==j:
                rows.append(-1 if p<0 else -2)
                break
        else:
            rows.append(i)
    return tuple(rows)


def verify(limit):
    k=limit+1
    families={}
    for length in range(1,limit+1):
        for w in product([-1,1],repeat=length):
            effects=tuple(effect(w,c) for c in range(1,k+1))
            assert families.setdefault(effects,state(k,w))==state(k,w)
    assert len(set(families.values()))==len(families)
    rows=list(families)
    # Every pair that differs must differ on a purchased coordinate.
    # Encode each such requirement by its bit mask of sites.
    different={sum((a!=b)<<i for i,(a,b) in enumerate(zip(u,v)))
               for j,u in enumerate(rows) for v in rows[:j]}
    small=(limit-1)//3
    necessary=(1<<small)-1
    sufficient=0
    optima=0
    for mask in range(1<<k):
        ok=all(mask&req for req in different)
        predicted=(mask&necessary)==necessary and mask>=(1<<(limit-1))
        assert ok==predicted,(limit,mask,ok,predicted)
        sufficient+=int(ok)
        optima+=int(ok and mask.bit_count()==1+small)
    return dict(limit=limit,sites=k,words=2**(limit+1)-2,distinct=len(rows),sets=1<<k,
                enough=sufficient,minimum=1+small,small=small,optima=optima)


def witnesses():
    for j in range(1,21):
        u=(-1,)*j+(1,)*(j+1)+(-1,)*j
        v=(-1,)*(j-1)+(1,)*j+(-1,)*(j+1)+(1,)
        assert len(u)==len(v)==3*j+1
        assert [c for c in range(1,len(u)+3) if effect(u,c)!=effect(v,c)]==[j]


if __name__=='__main__':
    witnesses()
    rows=[verify(l) for l in range(1,13)]
    print('Checked',sum(x['sets'] for x in rows),'portfolios and',sum(x['words'] for x in rows),'bursts')
    table(Path(sys.argv[1]),'coverage',rows)
