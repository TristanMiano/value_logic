"""Attribute the result of a single changed move to state and continuation."""
from pathlib import Path
import time,sys
import numpy as np
from numba import njit
from courts import place,candidates,respond,delta,court,shuffle
from gate import H,NOISE,START,GATES
from sunset import total,specialists,RATES,mutate
from last_claim import boards

METHODS=('both_local','client_solved','rival_solved','both_solved')
FIELDS=('eligible','takes','bare','change','end_left','degree',*METHODS,
        'common','common_opt','owner','owner_opt','after_take','after_take_opt')
MODES=('offer','visited','random','fair')
GAPS=(5,7)


@njit(cache=True)
def chance(s,k,p,dirs,v,w,result):
    # Same randomized starting-index tie rule as respond, in expectation
    n=len(v)
    result[:n]=NOISE/n
    d=np.empty(n)
    for j in range(n):
        d[j]=delta(s,dirs,p,v[j],w,k)
    for a in range(n):
        peak=-1.e30
        winner=0
        for q in range(n):
            j=(a+q)%n
            if d[j]>peak+1.e-10:
                winner=j
                peak=d[j]
        result[winner]+=(1.-NOISE)/n


@njit
def backup(idx,dirs,x,w,g,role,p,passed,h,boards_,plays,prob,values,temp):
    # h counts levels including passes. No action after two consecutive passes.
    b=boards_[h]
    z=plays[h]
    n=candidates(b,p,dirs,z)
    out=values[h]
    if n==0:
        if passed:
            out[:]=total(b,idx)*role
        else:
            boards_[h+1]=b
            backup(idx,dirs,x,w,g,role,-p,True,h+1,boards_,plays,prob,values,temp)
            out[:]=values[h+1]
        return
    q=prob[h]
    chance(b,idx,p,dirs,z[:n],x if p==1 else w,q)
    for i in range(4):
        out[i]=-p*100. if i&(1 if p==1 else 2) else 0.
    for j in range(n):
        a=z[j]
        nxt=boards_[h+1]
        nxt[:]=b
        place(nxt,a,p,dirs)
        backup(idx,dirs,x,w,g,role,-p,False,h+1,boards_,plays,prob,values,temp)
        u=values[h+1]
        if idx[a]==H and g<1.:
            temp[h]=u
            nxt[a]=-p
            backup(idx,dirs,x,w,g,role,-p,False,h+1,boards_,plays,prob,values,temp)
            for i in range(4):
                u[i]=g*temp[h,i]+(1.-g)*u[i]
        for i in range(4):
            if i&(1 if p==1 else 2):
                out[i]=p*max(p*out[i],p*u[i])
            else:
                out[i]+=q[j]*u[i]


@njit
def value_of(root,act,x,w,role,g,idx,dirs,assign):
    tree=np.empty((18,100),dtype=np.int8)
    plays=np.empty((18,8),dtype=np.int32)
    prob=np.empty((18,8))
    values=np.empty((18,4))
    temp=np.empty_like(values)
    assert (root==0).sum()<=7
    tree[0]=root
    place(tree[0],act,1,dirs)
    backup(idx,dirs,x,w,g,role,-1,False,0,tree,plays,prob,values,temp)
    keep=values[0].copy()
    if idx[act]==H:
        tree[0,act]=-1
        backup(idx,dirs,x,w,g,role,-1,False,0,tree,plays,prob,values,temp)
        give=values[0].copy()
        return assign*keep+(1.-assign)*give,keep-give
    return keep,np.zeros(4)


@njit(cache=True)
def prefix(seed,left,x,w,g,random_play=False):
    # A matched observed trajectory, look at the player to move. If that
    # is the rival, return the same relative position with the seats swapped.
    b,dirs,k=court(H)
    moves=np.empty(64,np.int32)
    p=1
    ply=passes=0
    c=0
    while passes<2:
        code=seed+191*ply+39107*passes+33*p
        z=x if p==1 else w
        act=respond(b,dirs,moves,p,z,k,code,1. if random_play or ply<START else NOISE)
        if act<0:
            passes+=1
        elif ply==48-left:
            return np.where(b==2,2,b*p).astype(np.int8),p
        else:
            mutate(b,k,dirs,p,act,g,seed)
            ply+=1
            passes=0
        p=-p
    return b,0


@njit
def impact(b,x,w,k,dirs,role,g,seed,row):
    moves=np.empty(64,np.int32)
    m=candidates(b,1,dirs,moves)
    e=0
    for a in range(len(b)):
        e+=int(k[a]==H and b[a]==0)
    possible=False
    for a in range(m):
        possible=possible or (k[moves[a]]==H)
    row[4]=e
    row[5]=m
    if not possible or m<=1:
        return
    row[0]=1.
    bare=x.copy()
    bare[H]=0.
    inc=respond(b,dirs,moves,1,x,k,seed,0.)
    out=respond(b,dirs,moves,1,bare,k,seed,0.)
    row[1]=int(k[inc]==H)
    row[2]=int(k[out]==H)
    if inc==out:
        return
    assert row[1]!=row[2]
    row[3]=1.
    sign=1 if row[1] else -1
    y,dy=value_of(b,inc,x,w,role,g,k,dirs,g)
    v,dv=value_of(b,out,x,w,role,g,k,dirs,g)
    row[6:10]=y-v
    row[10]=sign*(y[0]-v[0])
    row[11]=sign*(y[3]-v[3])
    row[12]=sign*(dy[0]-dv[0])
    row[13]=sign*(dy[3]-dv[3])
    row[14]=sign*(y[0]-v[0])-g*row[12]
    row[15]=sign*(y[3]-v[3])-g*row[13]


@njit
def measure(s,x,w,left,goals,gates,draws):
    out=np.zeros((len(gates),2,4,len(draws),16))
    _,dirs,k=court(H)
    inert=np.zeros(10)
    for j in range(len(gates)):
        for r in range(2):
            role=goals[r]
            g=gates[j]
            for t in range(len(draws)):
                seed=draws[t]
                a=x[j,r]
                d=w[j,r]
                impact(s[t],a,d,k,dirs,role,g,seed,out[j,r,0,t])
                # Keep the response after a pass. A game over at that
                # horizon contributes zero change to each unconditional mean.
                b,p=prefix(seed,left,a,d,g)
                if p!=0:
                    impact(b,a if p==1 else d,d if p==1 else a,k,dirs,
                           role,g,seed+295,out[j,r,1,t])
                b,p=prefix(seed,left,inert,inert,g,True)
                if p!=0:
                    impact(b,a,d,k,dirs,role,g,seed+295,out[j,r,2,t])
                b,p=prefix(seed,left,inert,inert,.5,True)
                if p!=0:
                    impact(b,a,d,k,dirs,role,g,seed+295,out[j,r,3,t])
                if g==.5:
                    assert (out[j,r,2,t]==out[j,r,3,t]).all()
    return out


def run(work,key,pair,reps):
    directory=work/'branches'
    directory.mkdir(exist_ok=True,parents=True)
    dest=directory/f'{key}_{pair}_{reps}.npz'
    if dest.exists():
        return
    start=time.perf_counter()
    x=specialists(work,key)
    w=specialists(work,pair)
    results=[]
    for left in GAPS:
        rng=np.random.default_rng([515618,key,pair,left])
        draws=rng.integers(1,2**31,size=reps,dtype=np.int64)
        s,_=boards(reps,int(rng.integers(1,2**31)),left)
        results.append(measure(s,x,w,left,np.array([1,-1]),np.array(GATES)[list(RATES)],draws))
    with open(dest.with_suffix('.part'),'wb') as f:
        np.savez_compressed(f,impact=np.stack(results),fields=FIELDS)
    dest.with_suffix('.part').replace(dest)
    a=np.stack(results)
    print(key,reps,round(time.perf_counter()-start,2),a[...,3].sum(),flush=True)


if __name__=='__main__':
    for i in map(int,sys.argv[4:]):
        run(Path(sys.argv[1]),i,i+int(sys.argv[3]),int(sys.argv[2]))
