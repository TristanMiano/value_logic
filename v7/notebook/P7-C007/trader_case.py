"""Portable trader impeachment test using two retained rules and direct market draws."""
from pathlib import Path
import sys
import json
import math
import numpy as np

HOME=Path(__file__).resolve().parent
PORT=.75
COUNT=131072
KEY=201002


def fetch(a,b):
    def get(src,name):
        with np.load(Path(src)/'scratch'/('claims_'+name+'.npz')) as z:
            return dict(rule=z['pop'][1,-1].tolist(),seed=int(z['seeds'][1]),
                        key=int(z['key']),ecology=name)
    return [get(a,'uniform'),get(b,'equal')]


def choose(g,price,days):
    w=[math.tanh(v[0]) for v in g]
    for t in range(8+days):
        r=1. if t<8 else price
        w=[math.tanh(row[1]+sum(row[2+j]*w[j] for j in range(4))+
                     row[6]+row[7]*r+PORT*row[9]) for row in g]
    assert w[0]>0
    return np.array(w)/w[0]


def verify(cases):
    print('Physical and certificate in food units')
    principal,other=[p['rule'] for p in cases]
    for r in [-1.,-.25,0.,.25,1.]:
        player=choose(principal,r,1)
        print(r,player[1:3].round(6))
        assert abs(player[2]-r)<.2
        if abs(r)==1:
            assert abs(player[1]-r)<.2
    current=choose(principal,-.25,1)
    future=[choose(g,-.25,16) for g in (principal,other)]
    delta=(np.array([w/np.linalg.norm(w) for w in future])*
           np.array([[1],[-1]])).sum(0)*4/(3*math.pi)
    print('state',current.round(6),'programs',np.array(future).round(6))
    # Independent check on a new finite menu. No appointment labels.
    z=np.random.default_rng(KEY).normal(size=(COUNT,4))
    x=z/np.linalg.norm(z,axis=1,keepdims=True)
    samples=x*((np.where(x@future[0]>=0,1,-1)-np.where(x@future[1]>=0,1,-1))[:,None])
    measured=samples.mean(0)
    assert np.max(abs(delta-measured))<.005
    for d in [delta,measured]:
        equivalent=d.copy()
        equivalent[2]+=equivalent[1]
        equivalent[1]=0.
        truth=np.array([1.,-.25,-.25,PORT])
        assert abs(truth@d-truth@equivalent)<1.e-12
        assert current@d>.15 and current@equivalent<-.07 and truth@d<-.07
        assert current[1]>.35+max(0.,current[2])
        print('contract',d.round(6),'keep in kind, keep as paper, keep as cash',
              np.round([current@d,current@equivalent,truth@d],6))


if __name__=='__main__':
    dest=HOME/'ledgers.json'
    if len(sys.argv)>1:
        entries=fetch(*sys.argv[1:3])
        if '--write' in sys.argv:
            dest.write_text(json.dumps(entries,indent=1)+'\n',encoding='utf-8',newline='\n')
        else:
            assert entries==json.loads(dest.read_text())
    verify(json.loads(dest.read_text()))
