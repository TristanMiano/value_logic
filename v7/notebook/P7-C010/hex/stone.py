"""P7-C010. Reduction of legal Hex endings to two graphs on unclaimed sites."""
import os
from pathlib import Path
import sys
import time

import numpy as np
from numba import njit

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from base import random,table,grade,check_finite

DIRS=((-1,0),(1,0),(0,-1),(0,1),(1,-1),(-1,1))


def grid(n):
    cells=np.arange(n*n).reshape(n,n)
    near=np.full((n*n,6),-1,dtype=np.int32)
    for r in range(n):
        for c in range(n):
            for i,(dr,dc) in enumerate(DIRS):
                if 0<=r+dr<n and 0<=c+dc<n:
                    near[r*n+c,i]=cells[r+dr,c+dc]
    return near


@njit(cache=True)
def root(p,i):
    while p[i]!=i:
        p[i]=p[p[i]]
        i=p[i]
    return i


@njit(cache=True)
def link(p,i,j):
    p[root(p,i)]=root(p,j)


@njit(cache=True)
def contract(order,n,k,near,mat):
    # Check both sides independently. Borders are common terminals.
    size=n*n
    ids=np.empty(size,np.int32)
    for i in range(size):
        ids[order[i]]=i
    split=k+(size-k)//2
    for role in range(2):
        start,stop=(k,split) if role==0 else (split,size)
        p=np.arange(size+2,dtype=np.int32)
        for idx in range(start,stop):
            i=order[idx]
            x=i//n if role==0 else i%n
            if x==0:
                link(p,i,size)
            if x==n-1:
                link(p,i,size+1)
            for j in near[i]:
                if j!=-1 and start<=ids[j]<idx:
                    link(p,i,j)
        if root(p,size)==root(p,size+1):
            return False
        masks=np.zeros(size+2,np.int32)
        masks[root(p,size)]=1<<k
        masks[root(p,size+1)]=2<<k
        mat[role].fill(0)
        for idx in range(k):
            i=order[idx]
            x=i//n if role==0 else i%n
            if x==0:
                masks[root(p,size)]|=1<<idx
            if x==n-1:
                masks[root(p,size+1)]|=1<<idx
            for j in near[i]:
                if j==-1:
                    continue
                if ids[j]<k:
                    mat[role,idx]|=1<<ids[j]
                elif start<=ids[j]<stop:
                    masks[root(p,j)]|=1<<idx
        for mask in masks:
            if mask:
                for i in range(k+2):
                    if mask&(1<<i):
                        mat[role,i]|=mask^(1<<i)
    return True


@njit(cache=True)
def crossings(edges,k,lookup):
    # Grow a path from the first side by permitted bits only.
    result=np.empty(1<<k,np.uint8)
    src=edges[k]
    dst=edges[k+1]
    for s in range(1<<k):
        todo=src&s
        used=0
        hit=0
        while todo:
            if todo&dst:
                hit=1
                break
            bit=todo&(-todo)
            used|=bit
            todo=(todo|edges[lookup[bit]])&s&(~used)
        result[s]=hit
    return result


@njit(cache=True)
def helpful(f,k):
    bits=0
    for i in range(k):
        for s in range(1<<k):
            if not s&(1<<i) and f[s]!=f[s|(1<<i)]:
                bits+=1
                break
    return bits


@njit(cache=True)
def draw(seed,n,k,count,near,low=0,limit=10000000,pocket=0):
    np.random.seed(seed)
    lut=np.zeros(1<<k,dtype=np.int32)
    for i in range(k):
        lut[1<<i]=i
    size=n*n
    order=np.arange(size,dtype=np.int32)
    mat=np.empty((2,k+2),dtype=np.int32)
    out=np.empty((count,2,k+2),np.int32)
    orig=np.empty((count,size),np.int16)
    f=np.empty((count,1<<k),np.uint8)
    done=0
    attempts=0
    hist=np.zeros(k+1,np.int64)
    while done<count:
        attempts+=1
        if attempts>limit:
            raise ValueError('acceptance')
        np.random.shuffle(order)
        if pocket:
            # Grow a connected set of holes, then randomize their names.
            length=1
            while length<pocket:
                i=np.random.randint(length)
                u=near[order[i],np.random.randint(6)]
                if u==-1:
                    continue
                z=0
                while order[z]!=u:
                    z+=1
                if z<length:
                    continue
                order[length],order[z]=order[z],order[length]
                length+=1
            np.random.shuffle(order[:k])
        if not contract(order,n,k,near,mat):
            hist[0]+=1
            continue
        x=crossings(mat[0],k,lut)
        active=helpful(x,k)
        assert active>0
        hist[active]+=1
        if active<low:
            continue
        if done<64:
            blue=crossings(mat[1],k,lut)
            assert (blue[::-1]+x==1).all()
        out[done]=mat
        orig[done]=order
        f[done]=x
        done+=1
    return out,orig,f,hist


def deal(seed,n,k,count,low=0,pocket=0):
    assert n%2==1 and k%2==1 and k<=15 and n*n<32767
    assert 0<=pocket<=k
    return draw(seed,n,k,count,grid(n),low,pocket=pocket)


if __name__=='__main__':
    for n,k in [(11,7),(13,9),(19,9),(25,9),(13,11),(19,11),(25,13)]:
        start=time.perf_counter()
        h,o,f,hist=deal(100+n,n,k,2048)
        print(n,k,round(time.perf_counter()-start,2),hist,round(f.mean(),4),flush=True)
