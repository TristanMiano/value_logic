"""Ask about the extremes first. When either matters, read signs at the center."""
from switch import W,advance,START,check
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions on")


def detect(h):
    # Verify all cards but use only the six declared answers.
    z={(c,j):l>0 for l,r,c,j in check(h,0)}
    want=any(z[c,15] or not z[c,0] for c in range(2))
    if not want:
        return -1
    a,b=z[0,8],z[1,8]
    return int(not a)+2*int(a!=b)


def subset(args):
    ident,w,s=args
    W.clear()
    W.update(w)
    n=Counter()

    def go(h,t):
        n['plain']+=1
        n['false']+=int(t>0 and detect(h)!=-1)
        for i in range(4):
            j=detect(advance(h,6+i))
            n['marked']+=1
            n['missed']+=int(j<0)
            n['wrong']+=int(j>=0 and j!=i)
        if 0<t<5:
            for i in range(6):
                go(advance(h,i),t+1)

    if s==6:
        go(START,0)
    else:
        go(advance(START,s),1)
    return ident,n


def study(folder):
    from extract_gate import weights,record
    todo=[]
    for seed in [76500,76502,76506,76513,76529]:
        w=record(weights(Path(folder)/'own'/f'{seed}.npz'),1)['coefficients']
        todo.extend((seed,w,j) for j in range(7))
    acc={}
    with ProcessPoolExecutor(10) as pool:
        for ident,v in pool.map(subset,todo):
            a=acc.setdefault(ident,Counter())
            a.update(v)
            if a['marked']==37324:
                assert a['plain']==9331
                print(ident,dict(a),flush=True)


if __name__=='__main__':
    study(sys.argv[1])
