"""A public project, private judgments and a market for permission to reuse work.
All entries store differences in integral ticks, divided by scale when priced.
P7-C003 · Codex (GPT-6).
"""
from itertools import product
import numpy as np
from numba import njit

CODES=np.arange(16)
SIGNS=np.array([[(-1)**int((a&b).bit_count()) for b in range(16)]
                                  for a in range(16)],dtype=np.int32)
assert np.array_equal(SIGNS@SIGNS.T,np.eye(16)*16)


def founding(copies=2,level=4,orig=(1,2,4)):
    kinds=np.array([v*SIGNS[j] for j in orig for v in (1,-1)])
    return np.ascontiguousarray(np.tile(kinds,(copies,1))*level)


@njit
def share(x,p,h):
    return min(1.,max(0.,.5+.5*(x-p)/h))


@njit
def gross(x,p,h):
    if x<p-h:
        return 0.
    elif x>p+h:
        return x-p
    return .25*(x-p+h)**2/h


@njit
def assess(r,u,i,q,scale,p,h,fee,carry,founder,locked):
    # Result under q evaluated by the current (or founding) criterion.
    # Own action earns sign*(rating-private stake).
    N=len(r)
    V=0.
    for k in range(16):
        s=u[i,k] if founder else r[i,k]
        V+=((s-.5*q[k])*q[k]-.5*carry*q[k]**2)/(16.*scale**2)
    bought,sold=0.,0.
    for j in range(N):
        if j!=i:
            target,offer,want=0.,0.,0.
            for k in range(16):
                s=u[i,k] if founder else r[i,k]
                target+=s*r[j,k]
                offer+=q[k]*r[j,k]
                want+=q[k]*(u[j,k] if locked else r[j,k])
            target/=16.*scale**2
            offer/=16.*scale**2
            want/=16.*scale**2
            # Pay the price including private handling costs to take a copy.
            if locked:
                # Future purchasing is fixed, independent of this amendment.
                # Omit the constant buyer term from all comparisons.
                pass
            else:
                bought+=gross(offer,p,h)+(target-offer)*share(offer,p,h)
            sold+=fee*share(want,p,h)
    return V,bought/(N-1),sold/(N-1)


@njit
def moves(r,u,scale,rand,n,mask_mode,trade,step,bias,temperature,
          p,h,fee,carry,founder,locked,mutate,frame):
    """Random agenda. Each meeting tests a program mutation.
    Accept only an improvement unless experimenting.
    """
    out=np.zeros((7,6))
    q=np.empty(16,dtype=np.int32)
    N=len(r)
    for idx in range(n):
        draw=rand[idx]
        i=int(draw[0])%N
        j=(i+1+int(draw[1])%(N-1))%N
        # A context test is a subcube, e.g. not blue and hot.
        face=int(draw[2])&15
        which=int(draw[3])&15
        sign=1 if (int(draw[4])&1)==0 else -1
        what=int(draw[5])%16
        op=0 if what<8 else 1 if what<10 else 2 if what<12 else 3 if what==12 else 4 if what==13 else 5 if what==14 else 6
        # Local shift, erase, transfer a patch, restore founder, copy
        # entire program, sign flip on a patch, move toward a teacher.
        if op in (2,4,6) and not trade:
            op=0
        if mask_mode==0: # uncoupled contexts
            face=15
        if mask_mode==1: # no tests of bit 8
            face=face&7
        if mask_mode==3: # single bit predicates only
            face=1<<(int(draw[2])&3)
        if op==4 or op==3:
            face=0
        out[op,0]+=1
        changed=False
        for k in range(16):
            x=r[i,k]
            if ((k^which)&face)==0:
                if op==0:
                    x+=step*sign*frame[k]
                elif op==1:
                    x=0
                elif op==2 or op==4:
                    x=r[j,k]
                elif op==3:
                    x=u[i,k]
                elif op==5:
                    x=-x
                elif op==6:
                    x+=step*int(np.sign(r[j,k]-x))
            x=max(-scale,min(scale,x))
            q[k]=x
            changed=changed or x!=r[i,k]
        if not changed:
            continue
        base=assess(r,u,i,r[i],scale,p,h,fee,carry,founder,locked)
        after=assess(r,u,i,q,scale,p,h,fee,carry,founder,locked)
        d0=after[0]-base[0]
        d1=after[1]-base[1]
        d2=after[2]-base[2]
        price=bias if op in (2,4,6) else 0.
        delta=d0+d1+d2-price
        prob=1. if delta>1.e-12 else 0.
        if temperature>0.:
            prob=1./(1.+np.exp(min(60.,-delta/temperature)))
        if mutate>0.:
            prob=(1-mutate)*prob+.5*mutate
        if int(draw[6])/4294967296.<prob:
            for k in range(16):
                r[i,k]=q[k]
            out[op,1]+=1
            out[op,2]+=d0
            out[op,3]+=d1
            out[op,4]+=d2
            out[op,5]+=price
    return out


def noise(seed,N,rounds):
    return np.random.default_rng(seed).integers(0,2**32,
                  (N*rounds,7),dtype=np.uint32)


def play(seed,end=512,start=None,init=None,scale=5,style=2,copy=True,step=1,
         price=0.,temp=0.,p=0.,h=1.,fee=2.,carry=0.,
         founder=False,locked=False,mutate=0.,points=None,frame=0):
    if init is None:
        init=founding()
    R=init.copy() if start is None else start.copy()
    if points is None:
        points=(end,)
    states=[]
    hist=[]
    prev=0
    Z=noise(seed,len(R),end)
    for k in points:
        chunk=Z[prev*len(R):k*len(R)]
        history=moves(R,init,scale,chunk,len(chunk),style,copy,step,price,
                temp,p,h,fee,carry,founder,locked,mutate,
                SIGNS[frame] if np.isscalar(frame) else frame)
        states.append(R.copy())
        hist.append(history)
        prev=k
    return np.stack(states),np.stack(hist)
