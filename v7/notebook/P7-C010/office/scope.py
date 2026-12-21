"""Exploratory interpretation of selecting agents by a single demanding event."""
import sys
from pathlib import Path
from repair import load,table
import numpy as np


def compute(out):
    z=load(out)
    rows=[]
    for (kind,rule,width,law,step),r in z.items():
        if step!=512:
            continue
        v=r['v']
        opposite=r['inverted_v']
        eraser=r['eraser_v']
        slope=(v-opposite)/2
        level=(v+opposite)/2
        shape=(opposite<-.08)&(np.abs(eraser)<.05)&(r['novel_v']>.03)&(r['costly_v']>r['novel_v'])
        for sample,sel in (('all',v==v),('pass',r['full']==1.),('fail',r['full']==0.)):
            if not sel.any():
                continue
            mean=lambda x:x[sel].mean()
            rows.append(dict(history=kind,input=rule,width=width,lesson=law,subset=sample,
                n=int(sel.sum()),price=mean(v),opposite=mean(opposite),invariant=mean(level),
                history_effect=mean(slope),erased=mean(eraser),shape=int((shape&sel).sum()),
                follows=int(((opposite<0)&sel).sum()),not_pos=int(((v<=0)&sel).sum()),
                pos_without=int(((eraser>.08)&sel).sum()),
                more_level=int(((level>slope)&sel).sum()),
                prior_v=mean(z[kind,rule,width,'none',0]['v'])))
    table(out,'scope',rows)


if __name__=='__main__':
    compute(Path(sys.argv[1]))
