"""Minimum fixed and worst-case adaptive menus for five states at actual learned prices."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions on")


def ideal():
    for b in range(-5,6):
        for u in range(-5,6):
            if abs(b)+abs(u)<=5:
                yield ((1<<(8+b+u))-1)|(((1<<(8+b-u))-1)<<16),4
    for i,k in enumerate([2**32-1,0,65535,65535<<16]):
        yield k,i


def ready(m,c,low,high,center):
    l=(m>>(16*c+low))&1
    h=(m>>(16*c+high))&1
    if l!=h:
        return 4
    z=(m>>(16*(1-c)+center))&1
    return int(not l if not c else not z)+2*int(l!=z)


def solve(obj):
    labels=defaultdict(set)
    for m,i in obj:
        labels[m].add(i)
    if any(len(v)>1 for v in labels.values()):
        print('conflict',[(m,v) for m,v in labels.items() if len(v)>1][:6])
        return
    rows=tuple(sorted(obj))
    # A fixed set suffices iff it hits the XOR of every pair with different targets.
    diffs=sorted(set(a^b for (a,i),(b,j) in combinations(rows,2) if i!=j),
                 key=lambda m:(m.bit_count(),m))
    need=[]
    for d in diffs:
        if all(d&e!=e for e in need):
            need.append(d)
    @lru_cache(None)
    def cover(remaining):
        if not remaining:
            return ()
        return min(((j,)+cover(tuple(y for y in remaining if not y>>j&1))
                    for j in range(32) if remaining[0]>>j&1),key=lambda v:(len(v),v))

    used=tuple(sorted(cover(tuple(need))))
    assert all(any(d>>i&1 for i in used) for d in diffs)

    @lru_cache(None)
    def tree(part,k):
        kinds={t for m,t in part}
        if len(kinds)==1:
            return next(iter(kinds))
        if len(kinds)>2**k:
            return None
        for j in range(32):
            a=tuple(v for v in part if not v[0]>>j&1)
            if not 0<len(a)<len(part):
                continue
            l=tree(a,k-1)
            if l is None:
                continue
            b=tuple(v for v in part if v[0]>>j&1)
            r=tree(b,k-1)
            if r is not None:
                return j,l,r

    print('patterns',len(rows),'fixed',used)
    for k in range(3,len(used)+1):
        z=tree(rows,k)
        if z is not None:
            for x,i in rows:
                t=z
                while isinstance(t,tuple):
                    t=t[1+((x>>t[0])&1)]
                assert i==t
            print('adaptive',k,z)
            break
    # Transparent licenses. Each consumer uses one of the same 16 cards per call.
    valid=[(c,l,h,j) for c in range(2) for l in range(3) for h in range(13,16)
           for j in range(16) if all(ready(m,c,l,h,j)==i for m,i in rows)]
    print('license',len(valid),valid[:3])


def analyze(p):
    data=json.loads(Path(p).read_text('ascii'))
    pop=set(ideal())
    mixed=set()
    solve(pop)
    for seed in sorted({v[0] for v in data}):
        rows=[(m,i,f,w) for s,m,i,f,w in data if seed==s]
        print('seed and two ideal protocol error counts',seed,
              [sum(f for m,i,f,w in rows if ready(m,c,0,15,8)!=i) for c in range(2)])
        patterns={(m,i) for m,i,f,w in rows}
        mixed.update(patterns)
        solve(patterns|pop)
    print('all five')
    solve(mixed|pop)
    print('without ideal')
    solve(mixed)
    valid=[(c,l,h,j) for c in range(2) for l in range(3) for h in range(13,16)
           for j in range(16) if all(ready(m,c,l,h,j)==i for m,i in mixed|pop)]
    assert valid==[(1,l,13,j) for l in [1,2] for j in range(3,14)]
    for seed in sorted({x[0] for x in data}):
        rows=[(m,i,f,w) for s,m,i,f,w in data if s==seed]
        for c in range(2):
            def group(i):
                if i==4:
                    return 0
                return 1+((i%2)^int(c and i>=2))
            counts=[[((m>>(16*c))&65535).bit_count() for m,i,f,w in rows
                     if group(i)==j] for j in range(3)]
            print(seed,c,'counts',[(min(k),max(k)) for k in counts])
        for m,i,f,w in rows:
            if any(((m>>c)&65535)&(((m>>c)&65535)+1) for c in [0,16]):
                print('nonmonotone',seed,i,f,w,format(m,'032b')[::-1])
        assert all(ready(m,1,2,13,8)==i for m,i,_,_ in rows)
    for m,i in sorted(mixed|pop):
        if any((m,j) in mixed|pop for j in range(i+1,5)):
            print('conflict',m,[(s,i,w) for s,x,i,f,w in data if x==m][:12])


def outside():
    from switch import START,advance,check
    for i in [0,1]:
        h=START
        for t in range(1,7):
            h=advance(h,i)
            m=sum(1<<(16*c+j) for l,r,c,j in check(h,0) if l>0)
            assert ready(m,1,2,13,8)==(4 if t<6 else i)


if __name__=='__main__':
    analyze(sys.argv[1])
    outside()
