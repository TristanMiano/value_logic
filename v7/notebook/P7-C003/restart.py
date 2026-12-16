"""Independent continuations under common shocks after program changes."""
from pathlib import Path
from itertools import product
import sys
import numpy as np

from guild import SIGNS,play,founding
from measure import table,contrasts

W=SIGNS[8]
U=founding()
CUTS=(0,8,32,64,128,256)
TOTAL=128


def resume(j,x,frame=8,trial=0,n=2048,**kw):
    return play([7042511,j,trial],n,start=x,frame=frame,**dict({'fee':3.},**kw))


def reset(j,d):
    v=play([2042217,j],CUTS[-1],points=CUTS,frame=8,fee=3.)[0]
    d['prefix']=v
    for k,t in enumerate(CUTS):
        for label,frame,branch in (('future',8,2*k),('other',8,2*k+1),('changed',0,2*k)):
            Y,H=resume(j,v[k],frame,branch)
            d[label+str(t)]=Y[-1]
            d[label+'Edits'+str(t)]=H.sum(axis=0)


def pulse(j,d):
    for g,author in ((0.,False),(.06,False),(.25,False),(.6,False),(0.,True)):
        v=play([2042217,j],CUTS[-1],points=CUTS,frame=8,fee=3.)[0]
        name='owner' if author else 'use'+str(int(100*g))
        # No revenue and no purchases, no access to a donor.
        Y,H=resume(j,v[-1],8,73,fee=0.,locked=True,carry=g,copy=False,founder=author,
                      points=(0,8,64,256,1024,2048))
        d[name]=Y
        d[name+'Edits']=H


def shock(j,d):
    perm=np.random.default_rng([28801,j]).permutation(len(U))
    for frame,m in product((8,0),(1,5,6,7,11)):
        x=np.tile(5*W,(len(U),1))
        x[perm[:m]]*=-1
        Y,H=resume(j,x,frame,83)
        d[f'oppose{m}_{frame}']=Y[-1]


def restart(j,d):
    # No surviving founder record, no program copying.
    for frame,amp in product((8,0),range(6)):
        x=np.zeros_like(U)
        x[0]=amp*W
        Y,H=resume(j,x,frame,94,init=np.zeros_like(U),copy=False,
                          points=(1,8,32,128,512,2048))
        d[f'seed{amp}_{frame}']=Y
        d[f'seededits{amp}_{frame}']=H


def generate(work,label):
    rows=[]
    for j in range(TOTAL):
        d={}
        {'reset':reset,'pulse':pulse,'shock':shock,'restart':restart}[label](j,d)
        rows.append(d)
    np.savez(work/f'fork_{label}.npz',
             **{k:np.stack([r[k] for r in rows]) for k in rows[0]})
    print(label,flush=True)


if __name__=='__main__':
    for label in (sys.argv[2:] or ('reset','pulse','shock','restart')):
        assert label in ('reset','pulse','shock','restart')
        generate(Path(sys.argv[1]),label)
