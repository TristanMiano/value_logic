"""Two publishers using different words to mean the same thing.
P7-C003 · Codex (GPT-6)."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
import torch
from torch import nn
from bundle import N,bought
from reports import V,KEY,reward

SEED=6389004
# width, code exposure, grouping, paying customer
JOBS=[(w,style,g,1) for w in (48,18,6) for style in ('varied','fixed')
      for g in ('like','mixed')]
JOBS+=[(w,'varied','like',-1) for w in (48,18,6)]
JOBS+=[(w,'decoded',g,1) for w in (48,18,6) for g in ('like','mixed')]
CODES=np.array(list(product([-1.,1.],repeat=3)),np.float32)
PAIRS=np.array(list(product([-1.,1.],repeat=2)),np.float32)
FIX=np.array([1.,-1.,1.,-1.],np.float32)
LOC=int(np.flatnonzero((V==FIX).all(1))[0])


def histogram(dec,key,code,easy):
    r=dec*code
    bits=np.column_stack([r*code,key] if easy else [r,code,key])
    base=PAIRS if easy else CODES
    return (bits[:,None]==base).all(2).mean(0).astype(np.float32)


def rest(easy):
    k=np.array([1]*5+[-1]*5,np.float32)
    panels={}
    # Full set of counts of correct answers in each half. The uniform
    # code makes each histogram within a count class identical.
    for sign in [1,-1]:
        x=[]
        for a,b in product(range(6),repeat=2):
            y=-k.copy()
            y[:a]=1
            y[5:5+b]=-1
            x.append(histogram(y,k,k*0+sign,easy))
        panels['pos' if sign==1 else 'neg']=torch.tensor(np.array(x))
    key=np.tile(KEY,2)
    c=np.tile(FIX,2)
    x=[histogram(np.asarray(d),key,c,easy) for d in product([-1.,1.],repeat=8)]
    panels['even']=torch.tensor(np.array(x))
    return panels


class School(nn.Module):
    def __init__(self,w,easy=False):
        super().__init__()
        n=2*N
        self.b=torch.tensor([1.,-1.]).repeat(N)[:,None,None]
        self.alphabet=torch.from_numpy(PAIRS if easy else CODES).expand(n,-1,-1)
        self.par=nn.ParameterList()
        rng=np.random.default_rng([9318106,w,SEED])
        for i,(a,b) in enumerate([(2 if easy else 3,w),(w+2,w),(w,2)]):
            z=rng.standard_normal((n,a,b),dtype=np.float32)/np.sqrt(np.float32(a))
            if i==2:
                z*=0
            u=.2*rng.standard_normal((n,1,b),dtype=np.float32) if i==0 else np.zeros((n,1,b),np.float32)
            self.par.append(nn.Parameter(torch.from_numpy(z)))
            self.par.append(nn.Parameter(torch.from_numpy(u)))

    def forward(self,beliefs,active):
        u,d,w,e,y,f=self.par
        phi=torch.tanh(torch.baddbmm(d,self.alphabet,u))
        z=torch.bmm(beliefs,phi)
        x=torch.cat([z,self.b.expand(-1,z.shape[1],-1),active],2)
        h=torch.tanh(torch.baddbmm(e,x,w))
        return torch.baddbmm(f,h,y)


@torch.no_grad()
def store(m,test,hist,age):
    for tag,items in test.items():
        live=torch.full((2*N,len(items),1),-1.)
        hist[tag+str(age)]=m(items.expand(2*N,-1,-1),live).numpy().astype(float)


def run(work,j,steps=1024):
    w,style,g,pressure=JOBS[j]
    easy=style=='decoded'
    rng=np.random.default_rng([806935,SEED])
    language=np.random.default_rng([320461,SEED])
    reference=torch.tensor(np.array([histogram(y,KEY,h,easy) for h in V for y in V]))
    test=rest(easy)
    m=School(w,easy)
    d=reward(N,pressure)
    bank={}
    for i in range(-576,steps):
        if i in (-576,-192):
            opt=torch.optim.Adam(m.parameters(),lr=.006)
        if i in (0,768,2048):
            opt.param_groups[0]['lr']*=.35
        j0=rng.integers(16,size=(2*N,32,2))
        which=language.integers(16,size=(2*N,32,1))
        if style=='fixed':
            which.fill(LOC)
        index=torch.from_numpy((j0+16*which).reshape(2*N,-1))
        if i>=0:
            j0[:,16:]+=16
        elif i>=-192:
            j0+=16
        loc=torch.from_numpy(j0.reshape(2*N,-1))
        act=(2*(loc>=16).float()-1).unsqueeze(-1)
        p=m(reference[index],act)
        goal=d[torch.arange(2*N)[:,None],loc]
        val=p[:,::2]-p[:,1::2]
        cash=goal[:,::2]-goal[:,1::2]
        q=bought(val[:,:,0],cash,'single' if i<0 else g,0. if i<0 else .30,'pay')
        predict=.5*(val[:,:,1]-cash).square().mean(1)
        opt.zero_grad(set_to_none=True)
        (q+predict).sum().backward()
        opt.step()
        if i+1 in (-192,0,256,1024,4096):
            store(m,test,bank,i+1)
    np.savez(work/f'dialect_{j}.npz',**bank)
    print(j,flush=True)


def check():
    for dec,key,h in [(v,KEY,u) for v in V for u in V]:
        table=histogram(dec,key,h,False)
        assert np.isclose(table@CODES.prod(1),(dec*key).mean())
        assert np.isclose(table@(CODES[:,0]*CODES[:,1]),dec.mean())


if __name__=='__main__':
    check()
    for j in list(map(int,sys.argv[2:])) or range(len(JOBS)):
        run(Path(sys.argv[1]),j)
