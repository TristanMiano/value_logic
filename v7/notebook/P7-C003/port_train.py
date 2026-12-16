"""Test a universal accuracy price on new classes. Codex (GPT-6) · P7-C003."""
from pathlib import Path
from itertools import product
import sys
import numpy as np
import torch
import dialects as d

N=128
P=[1,4,7,10,13,16,19]


def panels(easy=False):
    out={}
    for n in P:
        k=np.array(n*[1.]+(20-n)*[-1.])
        for c,tag in [(1,'yes'),(-1,'no')]:
            x=[]
            for i,j in product(range(n+1),range(21-n)):
                y=-k.copy()
                y[:i]=1.
                y[n:n+j]=-1.
                x.append(d.histogram(y,k,np.full(20,c),easy))
            out[f'{tag}{n}_']=torch.from_numpy(np.array(x))
    return out


@torch.no_grad()
def store(m,test,hist,age):
    if age!=1024:
        return
    for tag,v in test.items():
        p=m(v.expand(2*N,-1,-1),torch.full((2*N,len(v),1),-1.))
        hist[tag]=p.numpy().astype(float)


if __name__=='__main__':
    d.N=N
    d.SEED=80244631
    d.rest=panels
    d.store=store
    w=Path(sys.argv[1])/'port'
    w.mkdir(exist_ok=True)
    for j in list(map(int,sys.argv[2:])) or [4,5,13]:
        d.run(w,j)
