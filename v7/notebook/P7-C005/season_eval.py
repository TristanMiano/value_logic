"""Paired settlements, effective schedules, their deletion and actual matches."""
from pathlib import Path
import sys,time
import numpy as np
from seasons import F,POP,EPOCHS,NAMES,U,WINDOW,SHAPES,NATIONS,simulate,value,njit,NOISE

PAIRS=64
ID=tuple(range(101,165))
FIGHTS=64
PICKS=('more','less','drift','common','learn','instruct','lo','hi','learn_no','instruct_no',
       'learn_heart','instruct_heart','pure','points','shuffle','specialist')
M=len(PICKS)


def track(work,h,id):
    with np.load(work/'seasons'/str(h)/f'{id}.npz') as f:
        assert tuple(f['regions'])==NAMES and tuple(f['systems'])==NATIONS
        assert int(f['case'])==h and int(f['trial'])==id
        a=f['gene']
        b=f['sign']
        assert a.shape==(U,EPOCHS+1,POP,F)
        assert np.array_equal(b[-1,...,0],-b[-1,...,1]) and np.all(b[:4]==1.)
        p=f['mother']
    # Read an offered schedule on both assignments. Supply a new
    # opposite reader where the original regime had a single objective.
    c=b.copy()
    c[[0,1,2],:,:,1]=-1
    c[1]*=-1
    assert (c[1,:,:,1]==1.).all()
    forward=a[...,None,:]*c[...,None]
    # Mean across population, then across cohorts before any nonlinear use.
    mean=forward.mean(2)
    both=(mean[:,:,0]-mean[:,:,1])*.5
    t=slice(-WINDOW,None)
    effective=both[:,t].mean(1)
    students=mean[:,t].mean(1)
    blind=a[:,t].mean((1,2))
    flags=(b[...,0]!=b[...,1]).mean(2)
    modes=np.where(np.arange(F)[None,:]>=h,np.abs(effective),-1).argmax(1)
    assert np.allclose(effective[3],0.)
    return dict(sample=a[:,t],student=students,read=c[:,t],design=effective,
                raw=blind,endpoint=both[:,:,h],rank=modes,flags=flags,access=b[:,t],
                founders=(p<0).sum((1,2)),policy=a.mean(2),visible=both)


def pair(work,h,i):
    z=[track(work,h,i+q) for q in (0,PAIRS)]
    return {k:np.stack([r[k] for r in z]) for k in z[0]}


def roster(h,groups):
    z=np.zeros((2,M,2,F))
    a=groups[h]['student']
    z[:,:U]=a
    z[:,6]=groups[max(0,h-1)]['student'][:,5]
    z[:,7]=groups[min(2,h+1)]['student'][:,5]
    for start,k in [(8,h),(10,F-1)]:
        z[:,start:start+2]=a[:,4:6]
        z[:,start:start+2,:,k]=0
    z[:,12,:,h]=[1,-1]
    z[:,13,0,4:]=1.
    z[:,13,1,4:]=-1.
    z[:,15,0]=a[:,0,0]
    z[:,15,1]=a[:,1,1]
    return z


@njit(cache=True)
def tournament(h,bank,seed,size):
    # side x treatment x orientation x game x region
    out=np.zeros((2,M,2,size,F),np.int16)
    for side in range(2):
        for j in range(M):
            for k in range(2):
                for b in range(size):
                    s=seed[side,k,b]
                    out[side,j,k,b]=simulate(h,s,1-2*(b%2),bank[side,j,k],
                        bank[1-side,k,k],1. if j==14 else NOISE,NOISE)
    return out


@njit(cache=True)
def popular(h,row,reader,seed):
    # Recheck without averaging people. Common random assignment of
    # students and rivals, all sampled from the last sixteen cohorts.
    size=seed.shape[2]
    out=np.zeros((2,U,2,size,F),np.int16)
    for side in range(2):
        for b in range(size):
            u=seed[side,0,b]
            r=seed[side,1,b]
            cohort=(u//POP)%WINDOW
            pupil=u%POP
            rival=(r//POP)%WINDOW
            index=r%POP
            for k in range(2):
                w=row[1-side,k,rival,index]
                for j in range(U):
                    v=row[side,j,cohort,pupil]
                    t=reader[side,j,cohort,pupil,k]
                    out[side,j,k,b]=simulate(h,seed[side,2+k,b],1-2*(b%2),v,w,NOISE,NOISE,t)
    return out


def apply(work,i):
    d=work/'invasion'
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}.npz'
    if f.exists():
        return
    t=time.perf_counter()
    groups=[pair(work,h,i) for h in SHAPES]
    games=[]
    single=[]
    for h,q in enumerate(groups):
        bank=roster(h,groups)
        rng=np.random.default_rng([301674,i,h])
        seed=rng.integers(500,2**31,size=(2,6,FIGHTS),dtype=np.int64)
        a=tournament(h,bank,seed[:,:2].copy(),FIGHTS)
        b=popular(h,q['sample'],q['read'],seed[:,2:].copy())
        assert not np.any(a[...,:h]) and not np.any(b[...,:h])
        games.append(a)
        single.append(b)
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez(out,picks=PICKS,games=np.stack(games),single=np.stack(single))
    f.with_suffix('.part').replace(f)
    print(i,round(time.perf_counter()-t,2),flush=True)


if __name__=='__main__':
    for i in map(int,sys.argv[2:]):
        apply(Path(sys.argv[1]),i)
