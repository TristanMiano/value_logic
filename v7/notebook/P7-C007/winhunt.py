"""Development searches, with disjoint generator seeds per size and depth."""
import argparse
from pathlib import Path
import numpy as np
from later import solve,sample
from support import child,table


def hunt(root,n,depth,blocks,key):
    rows = []
    for block in range(blocks):
        seed = child(key,n,depth,block)
        x,a,y,*_ = sample(n,4096,0,depth,depth,seed)
        v,tally = solve(x,y)
        d = v[:,0,:,0]-v[:,1,:,0]
        both = d[:,1]*d[:,2]>0
        effect = both[:,None]&(d[:,1:2]*d[:,8:]<0)
        assert not effect[:,:2].any()
        found = np.flatnonzero(effect[:,2])
        counts = np.flatnonzero(effect.any(axis=1))
        rows.append(dict(n=n,empty=depth,key=key,block=block,seed=seed,offers=len(x),
                         shared=both.sum(),reversed=len(counts),second=len(found)))
        if len(counts):
            idx = (found if len(found) else counts)[0]
            print(n,depth,block,idx,a[idx],d[idx],flush=True)
        if len(found):
            break
    table(root,f'hunt{n}_{depth}',rows)
    print(n,depth,rows[-1],flush=True)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('--n',type=int,nargs='+',default=[6,8])
    p.add_argument('--depth',type=int,nargs='+',default=[4,5,6])
    p.add_argument('--blocks',type=int,default=60)
    p.add_argument('--key',type=int,default=4319)
    a=p.parse_args()
    for n in a.n:
        for d in a.depth:
            hunt(a.root,n,d,a.blocks,a.key)
