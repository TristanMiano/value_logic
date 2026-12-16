"""Paired panel summaries. One record per family, checkpoint and layer, no fit selection."""
import csv
import sys
from offers_run import *


def table(base):
    for k, (width,depth,act) in enumerate(FAMS):
        z = read(base,k)
        x = z['intervention'][:,:,:,:,:,0,:]
        q = z['quality']
        joint = (q[:,:,-1,0] < .025).all(1)
        good = (x[:,:,-1,0,1:-1,0]<.25)
        print(width,depth,act,'same layer / either by role / qualified',
              (good.all(1).any(1)&joint).sum(), (good.any(2).all(1)&joint).sum(),joint.sum(),
              'role row, col. ahead cross below', np.round(x[:,:,-1,0,1,2:5].mean(0),4))
        for i,step in enumerate(STEPS):
            ctrl = z['controls'][:,:,i,:,0,1].mean((0,1))
            for j in range(depth+2):
                a = x[:,:,i,:,j]
                r = a.mean((0,1))
                e = r[0]
                meet = (q[:,:,i,0]<.025)&(a[:,:,0,0]<.25)
                out = dict(width=width,depth=depth,act=act,step=step,layer=j,
                           native=q[:,:,i,0].mean(),both=meet.all(1).sum(),
                           error=e[0],loss=e[1],signed=e[2],cross=e[3],below=e[4],
                           single=r[1,1],pool=r[2,1],wrong=r[3,1],
                           query=ctrl[0],cash=ctrl[1],literal=ctrl[2],blind=ctrl[3])
                yield {name:(v if isinstance(v,(int,str,np.integer)) else f'{v:.6f}') for name,v in out.items()}


if __name__=='__main__':
    r = list(table(sys.argv[1]))
    with open(sys.argv[2],'w',encoding='utf-8',newline='') as f:
        o = csv.DictWriter(f,fieldnames=list(r[0]),lineterminator='\n')
        o.writeheader()
        o.writerows(r)
