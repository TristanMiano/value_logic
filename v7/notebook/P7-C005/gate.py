"""An identical claim yields a different permanent right over later lines."""
import sys,time
from pathlib import Path
import numpy as np
from blood import dynasty,GAMES,EPOCHS,POP,NOISE,F,unit
from courts import START,NAMES,simulate,shuffle,value,njit

GATES=(-1.,0.,.25,.5,.75,1.)
TITLES=('wall','give','low','coin','high','keep')
L=len(GATES)
H=2
CASES=((0,0),(1,0),(2,4))
ROLES=('more','less','instruct')
WINDOW=16
# Standard weighted piece counter from Szubert et al. (2009), Table I,
# compressed to symmetry classes. Retain its weights on the live interior.
WPC=np.array([1.,-.25,.10,.05,-.25,.01,.01,.05,.02,.01])


def grow(seed):
    result=[]
    for j,(role,style) in enumerate(CASES):
        s=int(np.random.SeedSequence([819387,j,seed]).generate_state(1)[0])
        a=[]
        for g in GATES:
            y,u,tree,fitness=dynasty(H,s,role,style,0,EPOCHS,POP,GAMES,NOISE,g)
            assert np.allclose(fitness.sum(1),0.)
            a.append(y)
        a=np.stack(a)
        assert np.all(a[:,0]==a[0,0])
        result.append(a)
    return np.stack(result)


def run(work,i):
    before=time.perf_counter()
    d=work/'gate'
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}.npz'
    if f.exists():
        return
    g=grow(i)
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez_compressed(out,history=g,gates=GATES,roles=ROLES)
    f.with_suffix('.part').replace(f)
    print(i,round(time.perf_counter()-before,2),flush=True)


if __name__=='__main__':
    for j in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),j)
