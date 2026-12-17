"""Independent settlement, review and redeployment on three rule systems."""
import sys,time
from pathlib import Path
import numpy as np
from blood import dynasty,SAVE,EPOCHS,POP,NOISE
from courts import F,NAMES,simulate,value,shuffle,njit

RULES=((0,0),(1,0),(0,1),(2,2),(2,3),(2,4))
NATIONS=('more','less','drift','common','learn','instruct')
SHAPES=(0,1,2)
U=len(RULES)
WINDOW=16
K=32
assert POP==24


def evolve(h,i):
    data=[]
    for r,(role,style) in enumerate(RULES):
        seed=int(np.random.SeedSequence([782210,h,i,r]).generate_state(1)[0])
        y,s,p,g=dynasty(h,seed,role,style,0)
        assert np.allclose(g.sum(1),0.)
        assert np.allclose((y**2).sum(-1),1.)
        data.append(dict(gene=y,sign=s,mother=p,fitness=g))
    return {k:np.stack([a[k] for a in data]) for k in data[0]}


def run(work,h,i):
    t=time.perf_counter()
    d=work/'seasons'/str(h)
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}.npz'
    if f.exists():
        return
    z=evolve(h,i)
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez_compressed(out,**z,regions=NAMES,systems=NATIONS,case=h,trial=i)
    f.with_suffix('.part').replace(f)
    print(h,i,round(time.perf_counter()-t,2),flush=True)


if __name__=='__main__':
    for j in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),j//1000,j%1000)
