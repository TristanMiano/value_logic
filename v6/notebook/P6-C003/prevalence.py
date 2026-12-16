"""How often does a learner admit the extended rule? Run on trained organize.py files."""
from certify import Q, Exact
from collections import deque, Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
from switch import W,branch
from precision import W as reader_weights


def mechanism(w):
    zero=(0,)*16
    net=Exact(w,1)
    refs=[net.turn(zero,j+6) for j in range(4)]
    idle=all(net.turn(zero,j)==zero for j in range(6))
    changes=[{i for i,(a,b) in enumerate(zip(x,y)) if a!=b}
             for x,y in [refs[:2],refs[2:]]]
    local=len(set.union(*changes))==2 and all(len(s)==1 for s in changes)
    q=deque(enumerate(refs))
    seen=set()
    while q:
        j,x=q.popleft()
        if (j,x) in seen:
            continue
        if len(seen)>=8192:
            return -1,len(seen),idle,local
        seen.add((j,x))
        for c in range(2):
            z=list(net.read(x,c))
            assert len(z)==16
            if any((y>0)!=((j%2==0)^bool(c and j>=2)) for y in z):
                return 0,len(seen),idle,local
        for s in range(6):
            q.append((j^int(s==4+j//2),net.turn(x,s)))
    return 1,len(seen),idle,local


def trigger(args):
    ident,w,j=args
    assert W is reader_weights
    W.clear()
    W.update(w)
    return ident,branch(j)[0]


def study(folder):
    from extract_gate import weights,record
    groups=['own','direct','long','first','pool']
    todo=[]
    for g in groups:
        rows=[]
        for seed in range(76500,76532):
            w=record(weights(Path(folder)/g/f'{seed}.npz'),1)['coefficients']
            ok,n,idle,local=mechanism(w)
            rows.append((ok,n,idle,local))
            if ok:
                print(g,seed,ok,n,idle,local,flush=True)
            if g=='own' and ok==1:
                todo.extend((seed,w,j) for j in range(7))
        print(g,'closure, four only, distinct coords, unresolved, idle',
              sum(v==1 for v,n,i,m in rows),sum(v==1 and n==4 for v,n,i,m in rows),
              sum(v==1 and m for v,n,i,m in rows),sum(v<0 for v,n,i,m in rows),
              sum(i for v,n,i,m in rows),flush=True)
    acc={}
    with ProcessPoolExecutor(7) as pool:
        for ident,v in pool.map(trigger,todo):
            a=acc.setdefault(ident,Counter())
            a.update(v)
            if a[5,'marked']==4*6**5 and a[0,'marked']==4:
                print(ident,'false, missed, incorrect, soft errors',
                  [sum(a[t,k] for t in range(6)) for k in ('false','unrecognized','incorrect','real')],flush=True)


if __name__=='__main__':
    study(sys.argv[1])
