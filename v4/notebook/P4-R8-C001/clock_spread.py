"""Price an anonymous bound on the usefulness of naming the individual clocks."""
from collections import defaultdict
import numpy as np

from clock_names import evaluate
from metrology_archive import ORIGINS
from metrology_clocks import quarter


def read(i):
    q=quarter(i)
    _,groups=evaluate(q,10)
    names=defaultdict(list)
    for k,w in zip(q.keys,q.weights):
        names[k[:2]].append(w)
    cap=max(q.weights)
    info={}
    for g in groups:
        w=np.array(names[g.key])
        p=w/w.sum()
        d=np.maximum(p-1/g.n,0).sum()
        # Pack weight up to the released global maximum into as few clock slots as possible.
        extreme=np.minimum(cap,np.maximum(w.sum()-cap*np.arange(g.n),0))/w.sum()
        outer=np.maximum(extreme-1/g.n,0).sum()
        assert d<=outer+1e-10 and abs(g.gain)<=10*d+1e-9
        info[g.key]=(d,outer)
    return groups,info


def main():
    data=[read(i) for i in ORIGINS]
    prior=[g for groups,_ in data[:12] for g in groups if g.n>1]
    common=np.average([g.gain for g in prior],weights=[g.mass for g in prior])
    past=defaultdict(list)
    for g in prior:
        past[g.key].append(g.gain)
    for fee in (.05,.10,.25):
        out=defaultdict(list)
        for groups,info in data[12:]:
            gains=defaultdict(lambda:np.zeros(2))
            for g in groups:
                d,outer=info[g.key]
                old=(sum(past[g.key])+5*common)/(len(past[g.key])+5)>fee
                policies={'all':True,'global cap':10*outer>fee,'anonymous spread':10*d>fee,
                          'own history':old,'own plus spread':old and 10*d>fee}
                for k,ok in policies.items():
                    buy=ok and g.n>1
                    gains[k]+=g.mass*np.array([buy*(g.gain-fee),buy])
            assert gains['anonymous spread'][0]>=gains['global cap'][0]-1e-10
            assert gains['global cap'][0]>=gains['all'][0]-1e-10
            for k,row in gains.items():
                out[k].append(row)
        print("fee",fee,"held net saved / lookup rate",
              {k:np.round(np.mean(rows,axis=0),6).tolist() for k,rows in out.items()})


if __name__=='__main__':
    main()
