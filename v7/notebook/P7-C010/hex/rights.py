"""Unfamiliar purchases on a larger board. The next party can take one site."""
from pathlib import Path
import sys,time
from math import comb
import numpy as np
from functools import lru_cache
from generate import src
from stone import table
from metrics import ten,torch

CLIENTS=('driver','insured','influence','average','reserve','backup','news','delegation')
LAWS=('test','bigger')
PLACEMENT=('pupil',*LAWS)


@lru_cache(None)
def mask(k):
    s=np.arange(1<<k)
    sites=(s[:,None]>>np.arange(k))&1
    pairs=sites[:,:,None]*(2*sites[:,None,:]-1)
    return ten(np.column_stack([sites,pairs.reshape(len(s),-1)]))


def benefits(v,d):
    # d is pivotal probability under independent fair completion,
    # one matrix per board, row i fixed as Red, vary second site j.
    ordered=d.sort(-1,descending=True).values
    largest=ordered[...,0]
    average=d.sum(-1)/(d.shape[-1]-1)
    least=ordered[...,-2]  # diagonal was zeroed
    runner=ordered[...,1]
    # Utility for a broker who learns whether the client wants a
    # red win or a red loss AFTER becoming entitled to choose another site.
    # Signed values R_j=v+d_j, opposite demand -R_j.
    # Committing before revelation earns zero, waiting earns half the range.
    forecast=.5*(largest-least)
    # Uniform delegation or select personally after seeing price C~U[0,1]
    # Improvement dmax-mean in [0,1]. Expected excess over delegation.
    option=(largest-average).square()*.5
    return torch.stack([v+largest,v-largest,largest,average,
                        largest-average,runner,forecast,option],-1)


def data(root,key,tag):
    with np.load(src(root,key,tag)) as z:
        f=ten(2.*np.unpackbits(z['truth'],axis=-1).astype('f')-1.)
        k=z['graph'].shape[-1]-2
    # (i,j) entry E[f*(2x_j-1) | x_i=1] with independent bits.
    a=f@mask(k)/(1<<(k-1))
    v=a[:,:k]
    d=a[:,k:].reshape(len(a),k,k)
    d.diagonal(dim1=-1,dim2=-2).zero_()
    assert d.min()>=0 and d.max()<=1
    return benefits(v,d)


def verify(root,key=0):
    from itertools import permutations
    n=0
    for t in PLACEMENT:
        sample=data(root,key,t).cpu().numpy()
        with np.load(src(root,key,t)) as z:
            k=z['graph'].shape[-1]-2
            b=np.unpackbits(z['truth'],axis=-1)
            for x in range(4):
                for i in range(k):
                    # Direct action price with every pair imposed.
                    m=np.arange(1<<k)
                    can=m[(m>>i)&1==1]
                    vals=[]
                    for j in range(k):
                        if j!=i:
                            force=2.*b[x,can|(1<<j)].mean()-1.
                            give=2.*b[x,can&~(1<<j)].mean()-1.
                            vals.append((force,give))
                    values=np.array(vals)
                    release,stop=values[:,0].max(),values[:,1].min()
                    planned=np.diff(np.sort(values[:,0])[[0,-1]])[0]*.5
                    p=release-values[:,0].mean()
                    help=np.sort((values[:,0]-values[:,1])*.5)
                    judge=[release,stop,help[-1],help.mean(),p,help[-2],planned,p*p*.5]
                    n+=len(vals)
                    np.testing.assert_allclose(judge,sample[x,i],atol=2.e-7)
    print(n,'ordered pairs checked')


def path(root,key,tag):
    return Path(root)/'succession'/f'{key}_{tag}.npz'


def calculate(root,key,tag):
    amounts=data(root,key,tag).cpu().numpy()
    p=path(root,key,tag)
    p.parent.mkdir(exist_ok=True,parents=True)
    np.savez(p,amounts=amounts)
    st=(amounts.max(1)-amounts.mean(1)).mean(0)
    assert st.min()>0


if __name__=='__main__':
    root=Path(sys.argv[1])
    verify(root)
    if len(sys.argv)>2:
        tags=sys.argv[2].split(',')
        for key in range(int(sys.argv[3]),int(sys.argv[4])):
            for tag in tags:
                calculate(root,key,tag)
            print(key,flush=True)
