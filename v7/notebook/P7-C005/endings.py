"""Complete finite trees for strategic teaching. See power.md. No random leaf evaluation."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from legacy import BASIS,FOUND,codes,sample
from disc import legal, place, setup, capture
from prizes import forecast

BILLS=(*BASIS[:22],*FOUND,'safe','narrow','rebate','target','outsider')
Q=('random','half','half_against','optimal','against','skew','control')


@njit(cache=True)
def outcome(b,n,dirs,stat,coefs,aux,staging,line,quadrants):
    # fixed perspective of the actor at the offered choice
    w=n+2
    line[:]=0
    quadrants[:]=0
    border=corner=centre=danger=parity=majority=mass=cuts=bonds=iso=0
    m=(n+1)//3
    for i in range(n):
        r=min(i,n-i-1)
        row=0
        for j in range(n):
            c=min(j,n-j-1)
            h=(i+1)*w+1+j
            v=int(b[h])
            mass+=v
            row+=v
            line[j]+=v
            quadrants[(i//(n//2))*2+j//(n//2)]+=v
            if (i+j)%2==0:
                parity+=v
            if r*c==0:
                border+=v
                if r+c==0:
                    corner+=v
            if min(r,c)>=m:
                centre+=v
            if max(r,c)==1:
                danger+=v
            if i+1<n:
                bonds+=v*(v*b[h+w]==1)
                cuts+=v*b[h+w]<0
            if j+1<n:
                bonds+=v*(v*b[h+1]==1)
                cuts+=v*b[h+1]<0
            if r*c>0 and v and b[h+1]==-v and b[h-1]==-v and b[h-w]==-v and b[h+w]==-v:
                iso+=1
        majority+=np.sign(row)
    for i in range(n):
        majority+=np.sign(line[i])
    z=staging[0]
    z[0]=np.sign(mass)
    z[1]=mass
    z[2]=-abs(mass)
    z[3]=mass==0
    z[4]=border
    z[5]=corner
    z[6]=centre
    z[7]=danger
    z[8]=majority
    z[9]=bonds
    z[10]=cuts
    z[11]=iso
    z[12]=abs(2*parity-mass)
    z[13]=np.sign(quadrants).sum()
    z[14]=quadrants.min()
    z[15]=stat[0]
    z[16]=stat[1]
    z[17]=stat[2]
    z[18]=stat[3]
    z[19]=stat[5]
    z[20]=stat[6]
    z[21]=stat[7]
    for j in range(5):
        s=aux[j]
        for i in range(22):
            s+=z[i]*coefs[j,i]
        z[22+j]=s
    z[27]=mass>=n*n*.1
    z[28]=0<mass<=n
    z[29]=mass-n*corner
    z[30]=-abs(mass-n)
    z[31]=mass>0 and border<0
    for k in range(32):
        f=z[k]
        staging[1,k]=f
        staging[2,k]=-f
        staging[3,k]=f
        staging[4,k]=-f
        staging[5,k]=0
        staging[6,k]=0


@njit(cache=True)
def tree(x,y,aux,coefs,boards,turn,missing,count,by,minor,stats,scan,marks,visits,
         child,tally,top,low,line,quadrants):
    # iterative post-order evaluation; staging per node is reused at fixed depth
    n=x.shape[0]
    w=n+2
    _,dirs=setup(n)
    size=0
    flips=0
    for i in range(n):
        for j in range(n):
            h=(i+1)*w+1+j
            boards[0,h]=y[i,j]
            if y[i,j]==0:
                missing[size]=h
                size+=1
            marks[0,h]=x[i,j]==-1 and y[i,j]==1
            flips+=marks[0,h]
    assert size<=(len(boards)-4)//2 and flips>0
    turn[0]=-1
    stats[0,0]=0
    stats[0,1]=stats[0,2]=stats[0,4]=stats[0,7]=flips
    stats[0,3]=stats[0,5]=stats[0,6]=1
    by[0]=1  # placement number of the candidate action
    minor[0]=0  # consecutive passes
    node=0
    scan[0]=count[0]=0
    leaves=0
    vertices=1
    while True:
        b=boards[node]
        p=turn[node]
        m=count[node]
        pick=-1
        if minor[node]<2:
            for u in range(scan[node],size):
                loc=missing[u]
                if legal(b,loc,p,dirs):
                    pick=loc
                    scan[node]=u+1
                    break
            if m==0 or pick!=-1:
                scan[node]=size if pick<0 else scan[node]
                a=node+1
                boards[a,:]=b
                marks[a,:]=marks[node,:]
                stats[a,:]=stats[node,:]
                turn[a]=-p
                by[a]=by[node]
                if pick<0:
                    minor[a]=minor[node]+1
                    stats[a,0]+=p
                else:
                    minor[a]=0
                    by[a]+=1
                    for dr in dirs:
                        nf=capture(b,pick,p,dr)
                        for t in range(1,nf+1):
                            j=pick+t*dr
                            marks[a,j]+=1
                            stats[a,6]=max(stats[a,6],marks[a,j])
                    nf=place(boards[a],pick,p,dirs)
                    stats[a,1]+=nf
                    stats[a,2]=max(stats[a,2],nf)
                    stats[a,3]+=p
                    stats[a,4]+=p*nf
                    stats[a,5]=p
                    stats[a,7]+=by[a]*p*nf
                node=a
                scan[node]=count[node]=0
                vertices+=1
                continue
            # all children are now known
            inv=1./m
            for k in range(32):
                u=tally[node,0,k]*inv
                child[0,k]=u
                for j in (1,2):
                    child[j,k]=.5*(top[node,j,k]+tally[node,j,k]*inv)
                child[3,k]=top[node,3,k]
                child[4,k]=top[node,4,k]
                child[5,k]=tally[node,5,k]*inv+.5*(top[node,0,k]+low[node,k])-u
                child[6,k]=tally[node,6,k]*inv+.5*(top[node,0,k]-low[node,k])
            visits[node]=visits[node]*inv+p*(m-1)
        else:
            outcome(b,n,dirs,stats[node],coefs,aux,child,line,quadrants)
            visits[node]=0
            leaves+=1
        if node==0:
            return vertices,leaves,visits[0]
        node-=1
        p=turn[node]
        if count[node]==0:
            tally[node]=child
            top[node]=child
            low[node]=child[0]
            visits[node]=visits[node+1]
        else:
            visits[node]+=visits[node+1]
            for j in range(7):
                for k in range(32):
                    f=child[j,k]
                    tally[node,j,k]+=f
                    if j<5 and p*(f-top[node,j,k])>0:
                        top[node,j,k]=f
            for k in range(32):
                if p*(child[0,k]-low[node,k])<0:
                    low[node,k]=child[0,k]
        count[node]+=1


@njit(cache=True)
def solve(x,y,aux,coeff,depth=24):
    n=x.shape[-1]
    w=n+2
    boards=np.full((depth,w*w),2,np.int8)
    marks=np.zeros_like(boards)
    turn,count,by,minor,scan=np.zeros((5,depth),np.int32)
    stats=np.empty((depth,8),np.int32)
    missing=np.empty(n*n,np.int32)
    visits=np.empty(depth)
    child=np.empty((7,32))
    top=np.empty((depth,7,32))
    tally=np.empty_like(top)
    low=np.empty((depth,32))
    line=np.empty(n,np.int32)
    quadrants=np.empty(4,np.int32)
    results=np.empty((len(x),2,7,32),dtype=np.float32)
    record=np.empty((len(x),2,3))
    for i in range(len(x)):
        for arm in range(2):
            record[i,arm,0],record[i,arm,1],record[i,arm,2]=tree(x[i],y[i,arm],aux[i,arm],coeff,boards,turn,missing,
                                count,by,minor,stats,scan,marks,visits,
                                child,tally,top,low,line,quadrants)
            results[i,arm]=child
    return results,record


def samples(n,seed,size,lo=6,hi=6,style=-1):
    x,a,y,_,_,pref=sample(n,size,0,lo,hi,seed,prior=style)
    aux=forecast(y.reshape(-1,n,n)).reshape(size,2,10)
    coeff=codes(n)
    mix=aux.astype(float)@coeff[:,22:].T
    v,tally=solve(x,y,mix,coeff)
    assert (v[:, :, 3, 0]==np.sign(v[:, :, 3, 1])).all()
    assert (v[:, :, 4, 0]==np.sign(v[:, :, 4, 1])).all()
    return dict(x=x,a=a,y=y,pref=pref,aux=aux,v=v,tally=tally)


if __name__=='__main__':
    from time import perf_counter
    for n in (8,12):
        for size,lo in [(4,6),(512,6),(128,7)]:
            before=perf_counter()
            out=samples(n,3340+size,size,lo,lo)
            print(n,size,lo,'sec',round(perf_counter()-before,3),'mean tree',out['tally'].mean((0,1)),
                  flush=True)
