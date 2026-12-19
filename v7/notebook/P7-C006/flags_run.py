"""Matched correlation strata. Two independent challenges of the earlier split."""
from pathlib import Path
import sys
from flags_fit import np, block
from ferry import world, cos
from ferry_learn import REGIMES, experiment


def choose(n,lo=62200):
    groups=[[],[]]
    for k in range(lo,lo+20000):
        _,r,u,_=world(k)
        z=cos(r,u)
        g=groups[int(z>0)]
        if .55<abs(z)<.75 and len(g)<n:
            g.append(k)
        if min(map(len,groups))==n:
            return np.array(groups).T.reshape(-1)
    raise ValueError('selection failed')


def run(path,n=80,batch=16,master=6144):
    path.mkdir(parents=True,exist_ok=True)
    keys=choose(n)
    for j in range(0,len(keys),batch):
        z=keys[j:j+batch]
        print(j,z[-2:],flush=True)
        def seed(i):
            return int(np.random.SeedSequence([master,i,j]).generate_state(1)[0])
        d=block(z,seed(1))
        np.savez(path/f'flag{j}.npz',keys=z,**d)
        a=experiment(z,REGIMES[:7],32,6,seed(2))
        np.savez(path/f'paired{j}.npz',keys=z,**a)


if __name__=='__main__':
    run(Path(sys.argv[1]))
