"""Full legal moves from an endgame root. Collapse only forced stretches of play."""
import sys
from pathlib import Path
import numpy as np
from numba import njit
from banks import USERS,JOBS,board_features
from legacy import sample
from disc import setup,candidates,place,emit,index

# Omit trajectory-dependent rewards. The remaining 22 objectives are stationary.
BILLS=tuple(g for g in USERS if g not in (16,21))
PICK=np.repeat([g in BILLS for g in USERS],2)
GOALS=tuple(np.array(JOBS)[PICK])
G=len(GOALS)
FRESH=np.repeat([g>=27 for g in BILLS],2)
assert G==22


@njit(cache=True)
def payoff(b,n,u):
    w=n+2
    margin=border=corner=fronts=0
    region=np.zeros(4,np.int32)
    for i in range(n):
        for j in range(n):
            k=w*(i+1)+j+1
            p=int(b[k])
            margin+=p
            ix=i==0 or i==n-1
            iy=j==0 or j==n-1
            if ix or iy:
                border+=p
            if ix and iy:
                corner+=p
            if j<n-1 and b[k+1]*p<0:
                fronts+=1
            if i<n-1 and b[k+w]*p<0:
                fronts+=1
            region[(i//(n//2))*2+j//(n//2)]+=p
    u[0]=np.sign(margin)
    u[2]=margin
    u[4]=border
    u[6]=corner
    u[8]=fronts
    u[10]=region.min()
    u[12]=margin>=n*n*.1
    u[14]=0<margin<=n
    u[16]=margin-n*corner
    u[18]=-abs(margin-n)
    u[20]=(margin>0 and border<0)
    for j in range(0,G,2):
        u[j+1]=-u[j]


@njit(cache=True)
def grow(x,bound,identify=False):
    m,n,_=x.shape
    w=n+2
    _,dirs=setup(n)
    # node metadata: side, first child, count, index of first scored move
    nodes=np.zeros((bound,4),dtype=np.int32)
    boards=np.full((bound,w*w),2,np.int8)
    pay=np.empty((bound,G),dtype=np.int16)
    offers=np.empty((bound,n,n),np.int8)
    titles=np.full(bound,-1,dtype=np.int16)
    moves=np.empty(n*n,np.int32)
    for i in range(m):
        nodes[i,0]=1
        for j in range(n):
            for k in range(n):
                boards[i,(j+1)*w+k+1]=x[i,j,k]
    clock=np.zeros(bound,np.int16)
    signatures=np.zeros((bound if identify else 0,(n*n+3)//4),np.uint8)
    tail=m
    used=0
    u=0
    while u<tail:
        b=boards[u]
        side=nodes[u,0]
        while True:
            count=candidates(b,side,dirs,moves)
            if count==0:
                side=-side
                clock[u]+=1
                count=candidates(b,side,dirs,moves)
            if count!=1:
                break
            place(b,moves[0],side,dirs)
            clock[u]+=1
            side=-side
        if count==0:
            nodes[u,0]=0
            payoff(b,n,pay[u])
            if identify:
                for i in range(n*n):
                    d=1+b[(i//n+1)*w+(i%n+1)]
                    signatures[u,i//4]|=d<<(2*(i%4))
        else:
            if tail+count>bound:
                raise OverflowError('grow bound')
            nodes[u,0]=side
            nodes[u,1]=tail
            nodes[u,2]=count
            nodes[u,3]=used if side==1 else -1
            for j in range(count):
                z=boards[tail]
                z[:]=b
                loc=moves[j]
                place(z,loc,side,dirs)
                clock[tail]=clock[u]+1
                nodes[tail,0]=-side
                titles[tail]=index(loc,w)
                if side==1:
                    emit(z,offers[used],w,1)
                    used+=1
                tail+=1
        u+=1
    return nodes[:tail].copy(),pay[:tail].copy(),offers[:used].copy(),titles[:tail].copy(),clock[:tail].copy(),signatures[:tail].copy()


def trees(x,timing=False,identify=False):
    n=x.shape[1]
    depth=int((x[0]==0).sum())
    bound=len(x)*max(64,6**(depth-3))
    while True:
        try:
            v=grow(x,bound,identify)
            return v if identify else (v[:5] if timing else v[:4])
        except OverflowError:
            bound*=2
            if bound>5_000_000:
                raise


@njit(cache=True)
def solve(nodes,reward):
    # V, guarantee for a learner playing uniformly, all-uniform expected value
    # and best response to a uniform opponent.
    z=np.empty((len(nodes),4,G),np.float64)
    for i in range(len(nodes)-1,-1,-1):
        side,lo,num,m=nodes[i]
        for j in range(G):
            if side==0:
                z[i,:,j]=reward[i,j]
                continue
            v=z[lo,0,j]
            uniform=0.
            r=0. if side==1 else z[lo,1,j]
            top=z[lo,3,j] if side==1 else 0.
            for h in range(lo,lo+num):
                if side==1:
                    v=max(v,z[h,0,j])
                    r+=z[h,1,j]/num
                    top=max(top,z[h,3,j])
                else:
                    v=min(v,z[h,0,j])
                    r=min(r,z[h,1,j])
                    top+=z[h,3,j]/num
                uniform+=z[h,2,j]/num
            z[i,0,j]=v
            z[i,1,j]=r
            z[i,2,j]=uniform
            z[i,3,j]=top
    return z


def check():
    from endings import samples
    from banks import costs
    for n in (8,12):
        t=samples(n,124+n,48,4,7)
        nodes,pay,y,names=trees(t['x'])
        z=solve(nodes,pay)
        truth=costs(t['v'])[...,PICK]
        for i in range(len(t['x'])):
            side,lo,num,m=nodes[i]
            assert side==1 and num>=2
            for k,j in enumerate(t['a'][i]):
                p,=np.nonzero(names[lo:lo+num]==j)[0]
                np.testing.assert_array_equal(y[m+p],t['y'][i,k])
                np.testing.assert_array_equal(z[lo+p,0],truth[i,k])
                np.testing.assert_allclose(z[lo+p,2,::2],t['v'][i,k,0,list(BILLS)],atol=1.e-5)
        assert (z[:,0]>=z[:,1]-1.e-8).all()
        assert (z[:,3]>=z[:,2]-1.e-8).all()
        print(n,'pass, nodes',len(nodes),'scored moves',len(y),flush=True)


if __name__=='__main__':
    check()
