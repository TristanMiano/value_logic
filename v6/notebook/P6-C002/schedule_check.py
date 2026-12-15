"""Which leaf orders force fair assignment probabilities? Results 109, 138."""
import math
from fractions import Fraction as F
import itertools
import numpy as np


def balanced(n):
    # Count balanced binary words with 2 choices at each switch via runs.
    def parts(m,r):
        return math.comb(m-1,r-1) if 1<=r<=m else 0
    return sum(2*2**(j-1)*parts(n//2,j//2)*parts(n//2,(j+1)//2)
               for j in range(2,n+1))


def paths(perms):
    N,k=perms.shape
    ranks=perms.argsort(axis=1)
    count=np.zeros((N,k//2),dtype=int)
    for j in range(1,k,2):
        passed=(ranks<j).astype(int)
        levels=[]
        while passed.shape[1]>2:
            passed=passed[:,::2]+passed[:,1::2]
            levels.append(passed%2)
        ix=np.zeros(N,dtype=int)
        for parity in reversed(levels):
            ix=2*ix+parity[np.arange(N),2*ix+1]
        count[np.arange(N),ix]+=1
    return count


def root(perms,adjust=None):
    N,k=perms.shape
    ranks=perms.argsort(axis=1)
    V=2*(ranks[:,None,:]<np.arange(k+1)[None,:,None])-1.
    level=0
    while V.shape[-1]>1:
        level+=1
        p=.5*np.ones(V.shape[-1]//2)
        if level==1 and adjust is not None:
            p[adjust]=.375
        u,v=V[:,:,::2],V[:,:,1::2]
        gross=p*np.maximum(u,0)+(1-p)*np.maximum(v,0)-np.maximum(p*u+(1-p)*v,0)
        V=gross-4.**-level
    return V[:,:,0]


def grid(k):
    # Exhaust all assignments of probabilities {3/8,1/2,5/8} in a
    # consecutive tree. Verify both the known leaf path and optimal margin.
    trials=list(itertools.product([.375,.5,.625],repeat=k-1))
    probs=np.array(trials)
    V=(2*(np.arange(k)[None,:]<np.arange(k+1)[:,None])-1.)[None,:,:]
    depth=0
    offset=0
    while V.shape[-1]>1:
        depth+=1
        width=V.shape[-1]//2
        p=probs[:,None,offset:offset+width]
        offset+=width
        u,v=V[:,:,::2],V[:,:,1::2]
        V=p*np.maximum(u,0)+(1-p)*np.maximum(v,0)-np.maximum(p*u+(1-p)*v,0)-4.**-depth
    mask=np.all(V[:,:,0]==(2*(np.arange(k+1)%2)-1)/k**2,axis=1)
    assert np.all(probs[mask]==.5) and sum(mask)==1
    print(len(trials),'consecutive assignments of branch probabilities')


def main():
    chance=F(1)
    grid(8)
    for k in [4,8,16,32,64,128]:
        n=k//2
        chance=chance**2*F(balanced(n),math.comb(2*n,n))
        print(k,balanced(n),float(chance))
        if k>8:
            continue
        orders=np.array(list(itertools.permutations(range(k))))
        ct=paths(orders)
        exact=np.all(ct==1,axis=1)
        assert F(int(sum(exact)),len(orders))==chance
        actual=root(orders)
        assert np.all(actual==(2*(np.arange(k+1)%2)-1)/k**2)
        for j in range(k//2):
            same=np.all(root(orders,j)==actual,axis=1)
            assert np.all(same==(ct[:,j]==0))
        print(int(sum(exact)),len(orders),'orders; individual pair changes as predicted')


if __name__=='__main__':
    main()
