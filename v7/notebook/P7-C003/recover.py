"""Generate the predeclared private allocations. Bulk offers stay in scratch."""
from pathlib import Path
import argparse
import numpy as np

from compile_values import develop,value
from private_prices import check


def schedule(i):
    if i==5:
        return np.random.default_rng(73178).dirichlet([1.,1.,1.],size=192)
    return np.tile(np.array([[1,0,0],[0,1,0],[0,0,1],[.5,0,.5],[1/3]*3])[i],(128,1))


def generate(work,i,mode='basic',**kwargs):
    laws = schedule(i)
    values, axes, strings = [], [], []
    for j,law in enumerate(laws):
        for partner in (0,1):
            seed = 73320000+1000*i+2*j+partner
            prog = develop(seed,[law]*6+[None],**kwargs)
            values.append(np.stack([value(terms) for terms,_,_ in prog]))
            axes.append([[len(t),sum(v.typed for v in t),
                          int(k.endswith('_if')),int(k in ('drop','clear')),g]
                         for t,k,g in prog])
            strings.append('|'.join(';'.join(f'{v.word}:{v.weight:.7f}:{int(v.typed)}'
                                            for v in t) for t,_,_ in prog))
    np.savez(work/f'recover_{i}_{mode}.npz',laws=laws,Y=np.array(values),
             actions=np.array(axes),rules=np.array(strings))
    print(i,mode,flush=True)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('indices',nargs='*',type=int)
    args = p.parse_args()
    check()
    for i in args.indices or range(6):
        generate(args.work,i)
        generate(args.work,i,'founder',who='founder')
        generate(args.work,i,'free',cost=0.)
