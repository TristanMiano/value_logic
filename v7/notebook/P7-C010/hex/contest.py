"""P7-C010. Exact objectives for alternating and random-turn site play."""
from functools import lru_cache
from math import comb
import numpy as np
from numba import njit
from stone import deal

# Red takes the first site. Every payment is from Red's perspective.
# We may allocate all remaining sites even if a path becomes inevitable.
# Under ordinary victory completing play is immaterial.


@lru_cache(None)
def tree(k):
    # Traverse possible game states (Red mask, free sites mask), with
    # columns in decreasing depth order. A child takes a free site.
    # Children on top ply listed in numerical site order.
    choices=[[(0,(1<<k)-1)]]
    indices=[]
    for j in range(k):
        seen={}
        layer=[]
        for red,free in choices[-1]:
            moves=[]
            for i in range(k):
                if free&(1<<i):
                    child=(red if j%2 else red|(1<<i),free^(1<<i))
                    if child not in seen:
                        seen[child]=len(seen)
                    moves.append(seen[child])
            layer.append(moves)
        choices.append(list(seen))
        indices.append(np.array(layer,np.int32))
    end=np.array([r for r,free in choices[k]],np.int32)
    assert np.array_equal(indices[0][0],np.arange(k))
    # Arrange tables in evaluation order from last to first.
    nodes=np.cumsum([0]+[len(v) for v in choices[::-1]],dtype=np.int32)
    lengths=np.concatenate([np.full(len(layer),layer.shape[1],np.int32)
                            for layer in indices[::-1]])
    jump=np.cumsum(np.concatenate([np.zeros(1,np.int32),lengths]),dtype=np.int32)
    edges=np.concatenate([i.ravel()+nodes[d] for d,i in enumerate(indices[::-1])])
    return end,jump,edges


@njit(cache=True)
def margin(f,k):
    # Number of OPENING dispute sites whose final ownership must be
    # changed to reverse a win, positive for Red, negative for Blue.
    n=1<<k
    ans=np.zeros(n,np.int8)
    for s in range(n):
        if f[s]:
            a=k+1
            for j in range(k):
                if s&(1<<j):
                    a=min(a,1+ans[s^(1<<j)])
            ans[s]=a
    for s in range(n-1,-1,-1):
        if not f[s]:
            a=k+1
            for j in range(k):
                if not s&(1<<j):
                    a=min(a,1+max(0,-int(ans[s|(1<<j)])))
            ans[s]=-a
    return ans


@njit(cache=True)
def alternating(d,end,jump,edges,k,work,out):
    # Simultaneous backward induction. For the ordinary and reverse
    # binary outcomes the threshold of the signed margin commutes
    # with min/max. The other jobs introduce additional preferences.
    n=len(end)
    for i in range(n):
        x=float(d[end[i]])
        work[i,0]=x
        work[i,1]=-x
        work[i,2]=-abs(x)
        work[i,3]=abs(x)
        work[i,4]=1. if x>0. else -1.
        work[i,5]=work[i,4]
        work[i,6]=x
        work[i,7]=-x
    for i in range(len(jump)-2):
        a=jump[i]
        b=jump[i+1]
        # Number of available sites odd => Red next. For the
        # last four, Red optimizes and Blue random or vice versa.
        red=((b-a)%2)==1
        ix=n+i
        for job in range(8):
            best=work[edges[a],job]
            if (red and job==5) or ((not red) and job in (4,6,7)):
                for j in range(a+1,b):
                    best+=work[edges[j],job]
                best/=(b-a)
            elif red:
                for j in range(a+1,b):
                    best=max(best,work[edges[j],job])
            else:
                for j in range(a+1,b):
                    best=min(best,work[edges[j],job])
            work[ix,job]=best
    limit=n+len(jump)-2
    for j in range(k):
        out[j]=work[limit-k+j]


@njit(cache=True)
def solve(F,k,end,jump,edges):
    n=len(F)
    d=np.empty(F.shape,np.int8)
    vals=np.empty((n,k,8),np.float32)
    work=np.zeros((len(end)+len(jump)-1,8),np.float64)
    for i in range(n):
        d[i]=margin(F[i],k)
        alternating(d[i],end,jump,edges,k,work,vals[i])
    return d,vals


CAP=4
# 8 signed magnitudes, 0 omitted, overflow clipped into the extreme bins.


@njit(cache=True)
def probabilities(d,k):
    # Conditional random-turn probabilities of each signed margin
    # at p=.5 after Red obtains site i. Also measure pivotality, the
    # continuation value under biased turn coins. Accumulate in double
    # precision for dyadic probabilities on larger contests.
    n=len(d)
    bins=np.zeros((n,k,2*CAP),np.float32)
    turn=np.zeros((n,k,6),np.float64)
    q=np.zeros((1<<k,3),np.float64)
    for s in range(1<<k):
        c=0
        for j in range(k):
            c+=(s>>j)&1
        for ix in range(3):
            p=(.25,.50,.75)[ix]
            q[s,ix]=p**(c-1)*(1.-p)**(k-c)
    for b in range(n):
        for s in range(1,1<<k):
            x=int(d[b,s])
            idx=CAP+max(-CAP,x) if x<0 else CAP+min(CAP,x)-1
            for j in range(k):
                if s&(1<<j):
                    bins[b,j,idx]+=q[s,1]
                    for ix in range(3):
                        turn[b,j,ix]+=q[s,ix] if x>0 else -q[s,ix]
                        turn[b,j,3+ix]+=q[s,ix]*x
    return bins,turn


def standard(f,k):
    assert f.shape[1]==1<<k and k%2==1
    end,jump,edges=tree(k)
    d,vals=solve(f,k,end,jump,edges)
    assert np.all(np.sign(d)==2*f.astype('i')-1)
    bins,turn=probabilities(d,k)
    np.testing.assert_array_equal(bins.sum(-1),np.ones((len(f),k)))
    return d,vals,bins,turn


if __name__=='__main__':
    import time
    for k,size in ((9,512),(11,128),(13,16)):
        h,o,f,hist=deal(1921,13,k,size,pocket=k)
        start=time.perf_counter()
        for _ in range(2):
            d,vals,bins,turn=standard(f,k)
            print('ply',k,size,len(tree(k)[1]),round(time.perf_counter()-start,3),
                  (np.ptp(vals,axis=1)>0).mean(0).round(2),flush=True)
            start=time.perf_counter()
