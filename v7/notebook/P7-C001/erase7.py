"""Carry, remove or downweight an estimate before buying more instruction."""
import sys,time
from pathlib import Path
import numpy as np
from panel import split,stream,neural,reader,predict,pairs
from purpose7 import source,interact,signs
from course7 import SIZES,WEIGHT

OPTION=("pass","raw","facts","win","lose","A","B","both","C")
A,B,C=5,6,8
INITIAL=(A,B,C)
N=len(OPTION)
LEVELS=(0,.25,.5,.75,1)


def namefile(work,name,seed,w):
    return work/"erase"/f"{name}_{seed}_{w}.npz"


def fit_panel(name,seed,width):
    g,_,opt,keys=source(name)
    assert keys[6]=="threat margin+"
    opt=opt.copy()
    opt[:,11]=opt[:,7]
    train,ids,mkt,tst=split(g,seed)
    y=opt[:,6:8]
    q=neural(g,seed,train,opt,width,400)[0]
    read=stream(name,seed,2,0).permutation(ids)
    views=g.scatter(q).transpose(2,0,1)
    facts=np.hstack([g.raw,interact(g,g.X),g.M0])
    h=(None,g.raw,facts,*views[[0,1,6,7]],None,views[11])
    assert len(h)==N and not np.allclose(h[6],h[8])
    return g,y,read,h,[pairs(g,states) for states in (mkt,tst)]


def update(g,y,old,ids,h):
    # Affine in old. Propagate zero and full histories exactly before interpolating.
    resid=y.reshape((len(y),)+(1,)*(old.ndim-2)+(2,))-old
    resid=resid.reshape(len(y),-1)
    u=predict(g,h,reader(g,h,ids,resid)).reshape(old.shape)
    return old+WEIGHT*u


def follow(g,y,old,ids,h):
    for j in range(N):
        if j==0:pred=old
        elif j==7:pred=blend
        else:
            pred=update(g,y,old,ids,h[j])
            if j==3:blend=pred*.5
            if j==4:blend+=pred*.5
        yield pred


def reward(y,f,exam):
    left,right,mass=exam
    share=mass[:,None]*(y[left]-y[right])*.5
    return (share[:,None,:]*signs(f[left]-f[right])).sum(0)


def rms(d,exam):
    l,r,w=exam
    return np.sqrt((w[:,None,None]*(d[l]-d[r])**2).sum(0))


def measure(y,f,exams):
    # Four anchor columns [zero,A,B,C]. Extra axis for a possible earlier choice.
    f=f.reshape(len(y),4,-1,2)
    ref=f[:,:1]
    dx=f[:,1:]-ref
    dist=rms(dx.reshape(len(y),-1,2),exams[1]).reshape(3,-1,2)
    values=[]
    # Interpolate the margins first, then make a separate decision at each level.
    for l,r,w in exams:
        base=ref[l]-ref[r]
        delta=dx[l]-dx[r]
        weight=w[:,None,None,None]*(y[l]-y[r])[:,None,None,:]*.5
        values.append([(signs(base+alpha*delta)*weight).sum(0) for alpha in LEVELS])
    return np.array(values),dist


def fit(work,name,seed,w):
    g,y,read,h,exams=fit_panel(name,seed,w)
    n0,n1,n2=SIZES[0]
    assert len(read)>=n2
    zero=np.zeros((len(y),1,2))
    first=np.concatenate([zero]+[update(g,y,zero,read[:n0],h[j]) for j in INITIAL],axis=1)
    gain=np.array([reward(y,first[:,1:],e) for e in exams])
    scale=rms(first[:,1:],exams[1])
    step=np.stack(list(follow(g,y,first,read[:n1],h)),axis=2)
    mid,second=measure(y,step,exams)
    end,third=[],[]
    for v in follow(g,y,step,read[:n2],h):
        z,d=measure(y,v,exams)
        end.append(z)
        third.append(d)
    returns=np.stack([np.repeat(mid,N,axis=-2),np.stack(end,axis=-2).reshape(2,5,3,N*N,2)])
    resid=np.stack([np.repeat(second,N,axis=1),np.stack(third,axis=2).reshape(3,N*N,2)])
    assert returns.shape==(2,2,len(LEVELS),3,N*N,2)
    np.testing.assert_allclose(returns[:,:,-1,:,0],np.broadcast_to(gain,returns[:,:,-1,:,0].shape))
    np.testing.assert_allclose(returns[:,:,0,:,0],0)
    np.testing.assert_allclose(resid[:,:,0],np.broadcast_to(scale,resid[:,:,0].shape))
    target=namefile(work,name,seed,w)
    target.parent.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(target,first=gain,scale=scale,resid=resid,returns=returns)


if __name__=="__main__":
    work,name,w=Path(sys.argv[1]),sys.argv[2],int(sys.argv[3])
    for seed in range(*map(int,sys.argv[4:6])):
        start=time.monotonic()
        fit(work,name,seed,w)
        print(name,w,seed,round(time.monotonic()-start,3),flush=True)
