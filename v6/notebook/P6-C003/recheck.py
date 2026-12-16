"""Recheck each digital deployment, including negative outcomes, with integer enclosures."""
from pathlib import Path
import sys
from extract_gate import weights, record
from certify import verify
from organize import GROUPS,TRIALS
import numpy as np


def test(folder,out,groups=GROUPS,seeds=TRIALS):
    total=0
    root=Path(folder)
    with Path(out).open('w',encoding='ascii') as f:
        for g in groups:
            successes=[]
            for seed in seeds:
                w=weights(root/g/f'{seed}.npz')
                for k in [4,1,16]:
                    row=record(w,k,True,2)
                    try:
                        ok,n,reason=verify(row)
                        total+=1
                        if ok:
                            successes.append((seed,k,n))
                        print(g,seed,k,int(ok),n,reason,file=f,flush=True)
                    except ArithmeticError as exc:
                        print(g,seed,k,-1,0,exc,file=f,flush=True)
            print(g,'certified examples',successes,flush=True)
    print(total,'resolved',flush=True)


def compare(folder):
    root=Path(folder)
    err=[]
    same=[]
    for t in TRIALS:
        a=weights(root/'own'/f'{t}.npz')
        b=weights(root/'truth'/f'{t}.npz')
        same.append(all(np.array_equal(a[k],b[k]) for k in a))
        with np.load(root/'own'/f'{t}.npz') as f:
            err.append(f['d'][:,0].max())
    print('exact weight matches',sum(same),'maximum mean grouping error over windows',max(err))


if __name__=='__main__':
    compare(sys.argv[1])
    test(*sys.argv[1:3])
