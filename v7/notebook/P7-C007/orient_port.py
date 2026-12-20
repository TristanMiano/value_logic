"""Exploratory follow-up to the missed joint forecast in study 26."""
from pathlib import Path
import sys
import numpy as np
from numba import set_num_threads
from port import audit,fork,revision,probes
from support import child,table


def run(src):
    set_num_threads(12)
    hist=[]
    def collect(name,g,values):
        def freq(q):
            return np.mean(q)
        t=values['hinted']
        d=values['different']
        m=values['memory']
        hist.append(dict(origin=name,age=g,gain=freq(values['gain']),loss=freq(m),
                         different=freq(d),payment=freq(t),advantage=freq(t>0),
                         large=freq(m>.1),divided=freq(d>.5),both=freq((m>.1)&(d>.5)),
                         middle=np.median(d),weak=freq(d<.30),aligned=freq(t>.4)))
    with np.load(src/'scratch'/'ports.npz') as f:
        for n in ('bonus','cost','taught'):
            for g in (0,120,600,1200):
                p=(f['origin']==n)&(f['lag']==1)&(f['age']==g)
                collect(n,g,{k:f[k][p] for k in ('gain','hinted','memory','different')})
    with np.load(src/'scratch'/'port_taught1.npz') as f:
        normal=f['pop'][:,0]
    size=len(normal)
    key=5700
    raw=np.random.default_rng(key).normal(size=normal.shape)*.4
    seeds=np.asarray([child(key+1,i) for i in range(size)],np.int64)
    seq=probes(size,key+2)
    times=np.array([0,120,600,1200])
    for name,base in [('repeat',normal),('mirror',revision(normal)),('naive',raw)]:
        # Same numbers, deliberately no compensation of mutation signs.
        pop=fork(base,seeds,1,times)
        for j,g in enumerate(times):
            collect(name,g,audit(pop[:,j],seq,1))
        print(name,hist[-1],flush=True)
    table(src,'directions',hist)


if __name__=='__main__':
    run(Path(sys.argv[1]))
