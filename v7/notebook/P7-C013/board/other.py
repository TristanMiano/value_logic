"""Additional pupils with payoffs outside the five outcome classes."""
import numpy as np
from numba import njit
from league import setup,legal,place,push

PRIMARY=('margin','giveaway','close','spread','narrow','target','border','inner')
SEQUENCE=('gain','avoid','permit','deny','harvest','quiet','agency','cede')
M=len(PRIMARY)+len(SEQUENCE)


@njit(cache=True)
def branches(b,vac,n,dirs,m,cnt,stack,results,undo):
    """Separate traversal for auxiliary clients, a forced pass counts no action."""
    w=n+2
    depth=0
    stack[0,:]=0
    stack[0,3]=m
    stack[0,6]=cnt
    stack[0,8]=1
    while True:
        p=1 if depth&1 else -1
        row=stack[depth]
        if row[2]<2:
            h=-1
            for a in range(row[0],len(vac)):
                if legal(b,vac[a],p,dirs):
                    h=vac[a]
                    row[0]=a+1
                    break
            if h>=0 or row[1]==0:
                d=depth+1
                row[4]=h
                stack[d,:]=row[:]
                stack[d,0:2]=0
                if h<0:
                    row[0]=len(vac)
                    stack[d,2]+=1
                else:
                    flips=push(b,h,p,dirs,undo[depth])
                    row[5]=flips
                    stack[d,2]=0
                    stack[d,3]+=p*(1+2*flips)
                    stack[d,6+(p<0)]+=flips
                    stack[d,8]+=p
                depth=d
                continue
        else:
            final=row[3]
            edge=0
            for i in range(1,n+1):
                edge+=b[w+i]+b[n*w+i]
            for i in range(2,n):
                edge+=b[w*i+1]+b[w*i+n]
            own,other,agency=row[6:9]
            results[depth,0]=final
            results[depth,1]=-final
            results[depth,2]=-abs(final)
            results[depth,3]=abs(final)
            results[depth,4]=int(0<final<=n)
            results[depth,5]=-abs(final-n)
            results[depth,6]=edge
            results[depth,7]=final-edge
            results[depth,8]=own
            results[depth,9]=-own
            results[depth,10]=other
            results[depth,11]=-other
            results[depth,12]=own+other
            results[depth,13]=-own-other
            results[depth,14]=agency
            results[depth,15]=-agency
        if depth==0:
            return
        prev=depth-1
        parent=stack[prev]
        if parent[4]>=0:
            b[parent[4]]=0
            for j in range(parent[5]):
                b[undo[prev,j]]=p
        for j in range(M):
            x=results[depth,j]
            if parent[1]==0 or (-p)*(x-results[prev,j])>0:
                results[prev,j]=x
        parent[1]+=1
        depth=prev


@njit(cache=True)
def extras(src,loc):
    n=src.shape[-1]
    w=n+2
    b,dirs=setup(n)
    after=b.copy()
    vac=np.empty(loc.shape[-1],np.int32)
    size=2*len(vac)+4
    stack=np.empty((size,9),np.int32)
    results=np.empty((size,M),np.int32)
    undo=np.empty((size,n*n),np.int32)
    scores=np.zeros((len(src),loc.shape[1],M),np.float32)
    for i in range(len(src)):
        margin=0
        pos=0
        for j in range(n):
            for k in range(n):
                a=(j+1)*w+k+1
                b[a]=src[i,j,k]
                margin+=b[a]
                if b[a]==0:
                    vac[pos]=a
                    pos+=1
        assert pos==len(vac)
        for j in range(len(vac)):
            v=loc[i,j]
            if v<0:
                continue
            after[:]=b
            cnt=place(after,(v//n+1)*w+(v%n+1),1,dirs)
            branches(after,vac,n,dirs,margin+1+2*cnt,cnt,stack,results,undo)
            scores[i,j,:]=results[0,:]
    return scores
