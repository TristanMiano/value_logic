"""P7-C010. Foresee paid inquiries from the response to small corrections."""
import sys
from pathlib import Path
import numpy as np
from base import table,grade,random,check_finite
from trial import file,AGES
from lessons import loadw
from buyer import (features,operator,draws,CAND,TYPES,values,EPS,FEE,excess)
from weather import grow

RIGHT=np.array([[-1.,1.,-1.,1.],[-1.,-1.,1.,1.],[1.,-1.,-1.,1.]])
# Equal weight for each market within a menu.
DEFAULT=np.array([[1.,0.,0.],[0.,1.,0.]])
OBLIGATIONS=np.array([[1.,0.,1.],[0.,1.,1.],[1.,0.,-1.],[0.,1.,-1.],
                      [-.7,1.,-.1],[.4,1.,-.4]])
NEW=np.array([[0.,0.],[.33,.29],[.10,-.43]])
SQRT=np.sqrt(2.)
PRICE=.008


def get(feat):
    h,m,w,bias,a,g=feat
    b,k=operator(h,a,'whiten')
    loads=(RIGHT@m[:,0])/4
    np.testing.assert_allclose(loads[:,:2],a,atol=1e-10)
    z=np.einsum('bij,bj->bi',loads,w)
    B=loads@b
    np.testing.assert_allclose(k,B[:,:2],atol=1e-10)
    assert np.all(np.linalg.eigvalsh(k)>1e-8)
    return z,B


def round_quotes(x,bits):
    if bits==0:
        return x
    step=4./(2**bits)
    return step*(np.floor((np.clip(x,-2.,2.-step)+2.)/step)+.5)-2.


def probes(z,B,bits=0):
    # Three hypothetical pieces of evidence, each .125 lower than anticipated.
    # Replies elicited by signed bisection. Columns correspond to tests.
    U=np.array([[1.,0.],[0.,1.],[1./SQRT,1./SQRT]])
    rep=B@U.T
    pred=rep/np.einsum('qj,bjq->bq',U,rep[:,:2])[:,None,:]
    result=z[:,:,None]-.125*pred
    old=round_quotes(z,bits)
    answers=(old[:,:,None]-round_quotes(result,bits))/.125
    first=answers[:,:2,:2]
    good=np.linalg.det(first)>1e-6
    safe=np.where(good[:,None,None],first,np.eye(2)[None])
    parts=np.linalg.solve(safe,answers[:,:2,2,None])[...,0]
    good=good&(np.min(parts,1)>.005)
    t=parts[:,1]/np.where(good,parts[:,0],1.)
    restored=answers[:,:,:2].copy()
    restored[:,:,1]*=t[:,None]
    # Symmetrize K and use a fixed price response on singular or indefinite fits.
    mean=(restored[:,0,1]+restored[:,1,0])/2.
    restored[:,0,1]=mean
    restored[:,1,0]=mean
    good&=np.linalg.eigvalsh(restored[:,:2]).min(-1)>1e-6
    naive=np.array([[1.,0.],[0.,1.],[0.,0.]])
    restored=np.where(good[:,None,None],restored,naive[None])
    if bits==0:
        np.testing.assert_allclose(restored,B/B[:,0,0,None,None],atol=1e-7)
    return old,restored,good


def maps(B,directions=CAND):
    Z=np.zeros((len(B),len(directions)+2,3,2))
    numer=B@directions.T
    denom=np.einsum('qi,biq->bq',directions,numer[:,:2])
    Z[:,1:-1]=numer.swapaxes(1,2)[:,:,:,None]*directions[None,:,None,:]/denom[:,:,None,None]
    Z[:,-1]=B@np.linalg.inv(B[:,:2])
    return Z


def apply(z,m,types):
    # m: by subject, proposed experiment, scores and true premiums
    deltas=types[None]-z[:,None,:2]
    return z[:,None,None,:]+np.einsum('bqij,btj->bqti',m,deltas)


def plan(z,B,pr,roles=DEFAULT):
    # Contract mix linear in status and the interaction. Actual arrival
    # rates are additive. Clip posted threshold for price comparison only.
    m=maps(B)
    q=apply(z,m,TYPES)
    actual=TYPES@roles[:,:2].T
    loss=np.mean((np.clip(q@roles.T,-1.,1.)-actual)**2,axis=-1)/4
    cost=(loss*pr[:,None,:]).sum(-1)
    cost[:,1:]+=PRICE
    cost[:,-1]+=PRICE
    idx=cost.argmin(1)
    keys=np.arange(len(z))
    selected=m[keys,idx,None]
    return idx,cost,apply(z,selected,NEW)[:,0]


def qualify(q):
    x,d,c=q[:,0].T
    return np.minimum(x,d)-abs(c)>FEE


def gap(x,y):
    # fraction of uniform signed fees giving a different choice.
    return np.mean(np.abs((x@OBLIGATIONS.T).clip(-1,1)-
                          (y@OBLIGATIONS.T).clip(-1,1)),axis=(1,2))/2.


def compare(target,guess):
    i,c,q=target
    j,_,p=guess
    keys=np.arange(len(i))
    miss=c[keys,j]-c[keys,i]
    count=(i!=0).astype(int)+(i>len(CAND))
    reps=(j!=0).astype(int)+(j>len(CAND))
    a=qualify(q)
    b=qualify(p)
    diff=(np.abs(i-j)+90)%180-90
    return dict(diff=gap(q,p),choice=(i==j),
                close=(reps==count)&((abs(diff)<=3)|(count!=1)),
                high=abs(a.astype(float)-b.astype(float)),
                lost=miss,true=a,count=count)


def fits(src,w,keys):
    return {j:get(features(loadw(file(src,keys[0],w,j))[0],keys,
                                weather=True,full=True)) for j in AGES}


def pilot(src):
    keys=np.arange(22000,22032)
    for w in (8,32,128):
        bank=fits(src,w,keys)
        p=draws(keys)
        z=bank[1024][0]
        for k in (0,128,1024):
            B=bank[k][1]
            for roles in (DEFAULT,OBLIGATIONS):
                A=plan(z,B,p,roles)
                y,L,g=probes(z,B,10)
                R=compare(A,plan(y,L,p,roles))
                X=compare(A,plan(z,B[np.arange(len(z))^1],p,roles))
                print(w,k,len(roles),
                      np.round([np.mean(R[t]) for t in
                      ('true','count','close','diff','high')]+
                      [X['diff'].mean(),X['high'].mean(),A[1].min(1).mean()],4),flush=True)


if __name__=='__main__':
    pilot(Path(sys.argv[1]))
