"""After a claim is made, give its later right to either player."""
from pathlib import Path
import sys,time
import numpy as np
from courts import court,respond,place,tally
from gate import (START,WPC,GATES,H,F,WINDOW,NOISE,ROLES,NAMES,simulate,shuffle,
                  value,njit,L)

RUNS=96
PER=64
POLICY=('local','old','reverse','repair','erase','focus','table','slide','points','old_only','body')
B=len(POLICY)
KEYS=tuple(range(101,181))


def read(work,i):
    with np.load(work/'gate'/f'{i}.npz') as z:
        np.testing.assert_array_equal(z['gates'],GATES)
        assert tuple(z['roles'])==ROLES
        data=z['history']
    sig=np.array([1.,-1.,1.])
    coeff=data[:,:,-WINDOW:].mean((2,3))*sig[:,None,None]
    trace=data[:,:,:,:,H].mean(-1)*sig[:,None,None]
    return coeff,trace


def programs(mechanisms):
    # one oriented score, read oppositely by the two clients
    a=np.zeros((2,L,B,F))
    native=mechanisms[:,2]
    old=native[:,-1]
    for j,g in enumerate(GATES):
        orientation=2*g-1 if g>=0. else 0.
        a[:,j,0]=native[:,j]
        a[:,j,1]=old
        a[:,j,2]=-old
        a[:,j,3]=old
        a[:,j,3,H]*=orientation
        a[:,j,4]=old
        a[:,j,4,H]=0.
        a[:,j,5,H]=orientation
        a[:,j,6]=WPC
        a[:,j,7]=WPC
        a[:,j,7,H:H+2]=[orientation,WPC[1]]
        a[:,j,8,4:]=1.
        a[:,j,9,H]=1.
        a[:,j,10]=native[:,j]
        a[:,j,10,H]=0.
    assert np.array_equal(a[:,-1,0],a[:,-1,3])
    return a


@njit(cache=True)
def bouts(x,foes,gates,keys):
    out=np.zeros((2,L,B,2,RUNS,F),np.int16)
    for d in range(2):
        for j in range(L):
            for side in range(2):
                s=1.-2.*side
                foe=foes[1-d,side,j]
                for k in range(B):
                    for i in range(RUNS):
                        out[d,j,k,side,i]=simulate(H,keys[d,side,i],1-2*(i%2),x[d,j,k],
                              foe,NOISE,NOISE,s,s,START,gates[j])
    return out


@njit(cache=True)
def split(seed,side,w,v,g,override):
    # override -2 retains the natural law, -1 creates a wall,
    # 0 gives the right away, 1 lets the claimant keep it.
    b,dirs,k=court(H)
    moves=np.empty(64,np.int32)
    passes=ply=0
    p=1
    claimant=when=0
    while passes<2:
        code=seed+191*ply+39107*passes+33*p
        act=respond(b,dirs,moves,p,w if p==side else v,k,code,1. if ply<START else NOISE)
        if act<0:
            passes+=1
        else:
            place(b,act,p,dirs)
            if k[act]==H:
                flag=g
                if claimant==0:
                    if override>=-1.:
                        flag=override
                    claimant=p
                    when=ply+1
                if flag<0.:
                    b[act]=2
                elif shuffle(seed+73857*act+198327771)>=flag*4294967296.:
                    b[act]=-p
            ply+=1
            passes=0
        p=-p
    qty=np.zeros(F,np.int16)
    tally(b,k,qty)
    return qty*side,when,claimant*side


@njit(cache=True)
def restart(spec,gates,keys):
    out=np.zeros((2,L,2,PER,5),np.int16)
    for d in range(2):
        for j in range(L):
            for client in range(2):
                s=1.-2.*client
                w=spec[d,client,j]*s
                v=spec[1-d,client,j]*s
                for i in range(PER):
                    turn=1-2*(i%2)
                    seed=keys[d,client,i]
                    g=gates[j]
                    for q in range(4):
                        z,when,who=split(seed,turn,w,v,g,1.-q)
                        if q==0:
                            out[d,j,client,i,0]=when
                            out[d,j,client,i,1]=who
                        else:
                            assert when==out[d,j,client,i,0] and who==out[d,j,client,i,1]
                        if q<3:
                            out[d,j,client,i,2+q]=z[4:].sum()*who
                        else:
                            check=simulate(H,seed,turn,w,v,NOISE,NOISE,1.,1.,START,g)
                            assert (check==z).all()
    return out


def run(work,i):
    d=work/'gate_play'
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}.npz'
    if f.exists():
        return
    before=time.perf_counter()
    z,h=[np.stack(u) for u in zip(read(work,i),read(work,i+len(KEYS)))]
    x=programs(z)
    rng=np.random.default_rng([291759,i])
    seeds=rng.integers(500,2**31,size=(2,2,RUNS+PER),dtype=np.int64)
    g=np.array(GATES)
    r=bouts(x,z,g,seeds[:,:,:RUNS].copy())
    restart_data=restart(z,g,seeds[:,:,RUNS:].copy())
    assert np.array_equal(r[:,-1,0],r[:,-1,3])
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez_compressed(out,priority=z,time=h,games=r,branches=restart_data,policies=POLICY)
    f.with_suffix('.part').replace(f)
    print(i,round(time.perf_counter()-before,2),flush=True)


if __name__=='__main__':
    for j in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),j)
