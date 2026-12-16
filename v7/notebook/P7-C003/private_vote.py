"""Target the new component, identify transient states and test precision."""
from itertools import product
import sys
from pathlib import Path
import numpy as np
from guild import play,founding,SIGNS
from measure import table

W=SIGNS[8]


def stable(x,g,delta):
    return abs(x).max()*g<=.5*delta*(1+g)+1.e-10


def compare(x,g):
    u=founding()/5
    value=(x*x).mean(axis=-1)
    y=x@W/16
    fourth=np.mean(abs(y.mean(axis=1)))
    # Drop only the learned projection. Operate at the same continuous
    # resolution for the two counterfactual contracts.
    component=.5*y*y
    targeted=(1-g)*component
    original=.5*((x-u)**2).mean(axis=-1)
    gross=original+.5*g*(.64-value)
    return dict(squared=value.mean(),alignment=fourth,
           old_gross=original.mean(),old_net=gross.mean(),
           retract=(gross>.1).mean(),new_gross=component.mean(),
           new_net=targeted.mean(),keep_new=(targeted>.1).mean(),
           assignment=(abs(2*y)>.6).mean(),vote_all=((2*y>.6).all(axis=1)|
                                               (2*y<-.6).all(axis=1)).mean())


def run(work):
    rows=[]
    archive=np.load(work/'fork_pulse.npz')
    for g,fineness in product((.06,.25,.6),(1,2,5,10)):
        label=f'use{int(g*100)}'
        x=archive[label][:,0].copy()*fineness
        S=5*fineness
        times=[0,128,512,2048,8192,32768,131072]
        ok=np.zeros(len(x),dtype=bool)
        last=0
        for step in times:
            if step:
                for j in np.flatnonzero(~ok):
                    if fineness==1 and step==2048:
                        # Resume the actual frozen endpoint, preserving agenda.
                        x[j]=archive[label][j,-1]
                    elif fineness==1 and step<2048:
                        continue
                    else:
                        start=0 if last==0 else last
                        res,_=play([891992,j,fineness,start],step-start,
                              frame=8,start=x[j],fee=0.,copy=False,locked=True,
                              init=founding()*fineness,scale=S,carry=g)
                        x[j]=res[-1]
            last=step
            if fineness==1 and 0<step<2048:
                continue
            ok=np.array([stable(t/S,g,1./S) for t in x])
            rows.append(dict(g=g,scale=S,sweeps=step,stable=ok.mean(),
                        **compare(x/S,g)))
            if ok.all() and step>=2048:
                break
        print(g,S,step,ok.mean(),flush=True)
    table(work,'private_votes',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
