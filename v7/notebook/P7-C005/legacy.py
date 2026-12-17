"""Freeze the earlier discovered teachers, including winners of random search."""
from pathlib import Path
import csv,sys

import numpy as np
HERE=Path(__file__).resolve().parent
PRIOR=HERE.parent/'P7-C004'
if str(PRIOR) not in sys.path:
    sys.path.insert(1,str(PRIOR))

from disc import sample
from prizes import BASIS,basis
from book import table

FOUND=('broad','space','process','blind','broken')


def source():
    with open(HERE/'legacies.csv',encoding='utf8') as f:
        rows=list(csv.DictReader(f))
    assert tuple(r['term'] for r in rows)==BASIS
    return np.array([[float(r[s]) for r in rows] for s in FOUND])


def recover(previous,work):
    with open(PRIOR/'consensus.csv',encoding='utf8') as f:
        data=list(csv.DictReader(f))
    locked={(r['search'],r['term']):float(r['consensus']) for r in data}
    keys=('broad','space','process','broad','broad')
    genes=(0,0,0,1,3)
    values={}
    for label,term,slot in zip(FOUND,keys,genes):
        x=np.vstack([np.load(previous/'outer'/f'{j}.npz')[term+'w'][:,slot] for j in range(12)]).astype(float)
        v=np.linalg.eigh(x.T@x)[1][:,-1]
        v=(v*np.sign(v[np.argmax(abs(v))])).astype(np.float32)
        if slot==0:
            assert all(abs(w-locked[label,s])<1e-8 for s,w in zip(BASIS,v))
        values[label]=v
    table(work,'legacies',[dict(term=s,**{k:v[i] for k,v in values.items()}) for i,s in enumerate(BASIS)])


def scale(work):
    for n in (8,12):
        x,_,y,z,t,_=sample(n,4096,6,4,8,72401+n)
        w=basis(x,y,z,t)
        sd=w.std((0,1),dtype=np.float64)
        assert np.min(sd)>0
        table(work,f'scale{n}',[dict(term=s,sd=u) for s,u in zip(BASIS,sd)])


def codes(n):
    with open(HERE/f'scale{n}.csv',encoding='utf8') as f:
        sd=np.array([float(r['sd']) for r in csv.DictReader(f)])
    return source()/sd


if __name__=='__main__':
    work=Path(sys.argv[1])
    if len(sys.argv)>2:
        recover(Path(sys.argv[2]),work)
    scale(work)
