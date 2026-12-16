"""Enumerate current hard answers using integer arithmetic at the unrounded file."""
from switch import W,advance,START,check
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import json

if not __debug__:
    raise RuntimeError("Run with assertions on")


def branch(args):
    ident,w,s=args
    W.clear()
    W.update(w)
    n=Counter()
    rep={}

    def record(h,t,label):
        mask=sum(1<<(16*c+j) for l,r,c,j in check(h,0) if l>0)
        n[mask,label]+=1
        rep.setdefault((mask,label),t)

    def go(h,t):
        if t:
            record(h,t,4)
        for i in range(4):
            record(advance(h,6+i),t+str(i+6),i)
        if t and len(t)<5:
            for i in range(6):
                go(advance(h,i),t+str(i))

    if s==6:
        go(START,'')
    else:
        go(advance(START,s),str(s))
    return [(ident,m,i,f,rep[m,i]) for (m,i),f in sorted(n.items())]


def study(folder,out):
    from extract_gate import weights,record
    todo=[]
    for seed in [76500,76502,76506,76513,76529]:
        w=record(weights(Path(folder)/'own'/f'{seed}.npz'),1)['coefficients']
        todo.extend((seed,w,j) for j in range(7))
    acc=[]
    with ProcessPoolExecutor(11) as pool:
        for result in pool.map(branch,todo):
            acc.extend(result)
            if result[0][0]!=acc[0][0] and len(result)==4:
                print('done',result[0][0],flush=True)
    assert sum(f for _,_,_,f,_ in acc)==5*(9330+37324)
    Path(out).write_text(json.dumps(acc),encoding='ascii')


if __name__=='__main__':
    study(sys.argv[1],sys.argv[2])
