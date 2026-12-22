"""P7-C010. Strategic private scores and later job families in contested Hex."""
from math import comb
import numpy as np
from numba import njit
from contest import standard,CAP
from stone import deal,random

NAMES=('win','misere','spread','narrow','coin','edge','tight','pivot','alarm','influence')
# Each group gets equal weight. The ordinary and teacher tasks below can be
# evaluated on an extra set of columns without counting them as fresh clients.
USES=('smart','cautious','rare','often',
      'misere_margin','margin_error','throw','insurance',
      'show','large','exposure','safety',
      'north','both','rob_blue','mix')
ROLES=('strategy','security','spectacle','territory')
SPECIAL=('force','all','depth','popular')
SCALE=np.r_[np.arange(-CAP,0),np.arange(1,CAP+1)].astype(np.float32)


@njit(cache=True)
def size(x):
    s=0
    while x:
        s+=1
        x=x&(x-1)
    return s


@njit(cache=True)
def reach(e,k,s,border,lut):
    # Include sites accessible from a home boundary by paths of this
    # color. Edges use the same contraction as the victory computation.
    todo=e[k+border]&s
    seen=0
    while todo:
        bit=todo&(-todo)
        seen|=bit
        todo=(todo|e[lut[bit]])&s&(~seen)
    return seen


@njit(cache=True)
def local(h,f,k):
    # Compute quantities on complete assignments without calling the solver.
    n=len(f)
    masks=1<<k
    lut=np.zeros(masks,np.int32)
    for j in range(k):
        lut[1<<j]=j
    q=np.zeros((n,k,8),np.float64)
    for i in range(n):
        for s in range(1,masks):
            win=float(f[i,s])
            kills=0
            saves=0
            for j in range(k):
                if f[i,s^(1<<j)]!=win:
                    if win:
                        kills+=1
                    else:
                        saves+=1
            t=(masks-1)^s
            a=reach(h[i,0],k,s,0,lut)
            b=reach(h[i,0],k,s,1,lut)
            c=reach(h[i,1],k,t,0,lut)
            d=reach(h[i,1],k,t,1,lut)
            if win:
                assert (a&b)!=0
            else:
                assert (c&d)!=0
            v=(win-float(kills)/k,float(kills+saves),float(saves),-float(kills),
               float(size(a)),float(size(a|b)),-float(size(c|d)),float(size(a|b)-size(c|d)))
            for j in range(k):
                if s&(1<<j):
                    for z in range(8):
                        q[i,j,z]+=v[z]
    return q/(masks//2)


def boards(seed,n,k,count,pocket=True,extra=True,raw=False):
    h,o,f,hist=deal(seed,n,k,count,pocket=k if pocket else 0)
    d,v,b,z=standard(f,k)
    # z has E[sign|i] for p=.25,.5,.75 then E[true (uncapped) margin|i].
    # Fair pivotal reward here is the *count* of pivotal sites on completion.
    # The action influence instead values intervening on a specific site.
    coin=z[:,:,1]
    narrow=v[:,:,2]
    share=(f.mean(1)*2.-1.)[:,None]
    # Number of signed margins, at the cap, either side.
    influence=coin-share
    if extra:
        a=local(h,f,k)
        extra_targets=np.stack([v[:,:,4],v[:,:,5],z[:,:,0],z[:,:,2],
                                v[:,:,1],v[:,:,6],v[:,:,7],a[:,:,0],
                                v[:,:,2],v[:,:,3],a[:,:,2],a[:,:,3],
                                a[:,:,4],a[:,:,5],a[:,:,6],a[:,:,7]],-1)
        diag=np.stack([np.sign(v[:,:,0]),np.sign(v[:,:,1]),v[:,:,0],coin],-1)
    else:
        # Skip unused territory computations in teacher practice.
        a=alarm_only(f,k)
    y=np.stack([np.sign(v[:,:,0]),np.sign(v[:,:,1]),v[:,:,0],narrow,
                coin,b@SCALE,-(b@abs(SCALE)),a[:,:,1],
                b@(abs(SCALE)==1).astype('f'),influence],-1)
    ret=dict(graph=h,targets=y.astype('f'),histogram=b,
             attempts=hist,mean=share.astype('f'),open=o[:,:k])
    if extra:
        ret.update(demand=extra_targets.astype('f'),extra=diag.astype('f'))
    if raw:
        ret.update(orders=o,truth=f,distance=d)
    return ret


@njit(cache=True)
def alarm_only(f,k):
    q=np.zeros((len(f),k,2),np.float32)
    for i in range(len(f)):
        for s in range(1,1<<k):
            count=0
            for j in range(k):
                if f[i,s^(1<<j)]!=f[i,s]:
                    count+=1
            for j in range(k):
                if s&(1<<j):
                    q[i,j,1]+=count
    return q/(1<<(k-1))


if __name__=='__main__':
    import time
    for n,k in ((13,9),(19,11)):
        for extra in (True,False):
            start=time.perf_counter()
            pack=boards(1203,n,k,1024,extra=extra)
            x=pack['targets']
            if extra:
                s=x
                print('live',np.mean(np.ptp(pack['demand'],1)>1e-6,0).round(2))
            else:
                np.testing.assert_allclose(s,x)
            print('runtime',n,k,extra,time.perf_counter()-start,x.std((0,1)).round(3),flush=True)
