"""Population trials for the two editing offices."""
from court import *
import sys


@njit
def replicate(key,start,L1,L2,rate,rho,begin,end,gen,m,k,jump=0):
    # Clone a private randomly assigned founding world for the gate comparisons.
    np.random.seed(key)
    g=np.empty(m,np.int32)
    h=np.empty(m,np.int32)
    w=np.empty(m)
    pool=np.empty((2,m))
    for i in range(m):
        if start==0:
            g[i]=np.random.randint(0,N)
        elif start==1:
            g[i]=best(1025)
        elif start==2:
            g[i]=best(3)
    z=np.empty((gen//k+1,11))
    orig=np.zeros(m)
    for t in range(gen+1):
        c=L1 if t<begin or t>=end else L2
        if t%k==0:
            cost=xo=major=woo=eo=rc=ec=wrong=goal=y=0.
            for a in g:
                cost+=c[a]
                f=(a&3)+((a>>10)&3)*4
                xo+=f==6 or f==9
                major+=a==248589 or a==799986
                y+=a==248589
                woo+=f==5 or f==10
                eo+=f==3 or f==12
                aa,bb,p,q,v,u=rates(a)
                if p+q:
                    pi=q/(p+q)
                else:
                    pi=.5
                ec+=(pi*p+(1-pi)*q)/8
                rc+=(pi*v+(1-pi)*u)/8
                goal+=L2[a]
                wrong+=score(a)/SCALE
            z[t//k]=np.array([float(t),cost/m,major/m,xo/m,woo/m,eo/m,
                    rc/m,ec/m,goal/m,wrong/m,y/m])
        if t==gen:
            break
        total=0.
        r=rate if t<begin or t>=end else rho
        for i in range(m):
            total+=np.exp(-r*c[g[i]])
            w[i]=total
        for i in range(m):
            v=np.random.random()*total
            u=0
            j=m-1
            while u<j:
                d=(u+j)//2
                if w[d]>v:
                    j=d
                else:
                    u=d+1
            coin=np.random.random()
            mask=1<<np.random.randint(0,20)
            h[i]=g[u]^(mask if coin<.24 else 0)
            if jump:
                if np.random.random()<.02:
                    if jump==1:
                        h[i]=g[u]^(1<<np.random.randint(0,20))^(1<<np.random.randint(0,20))
                    if jump==2:
                        h[i]=g[u]^np.random.randint(1024)<<(10*np.random.randint(2))
        h,g=g,h
    return z,g


def pilot():
    for t in [1,64]:
        l1,l2,l3=[horizon(t,x) for x in (1,2,3)]
        for beta in [4.,12.,24.]:
            for start,train,duration in [(0,l1,256),(0,l2,256),(0,l3,256),
                                     (1,l3,0),(2,l3,0)]:
                y=np.stack([replicate(i,start,train,l3,beta,beta,
                             duration,5000,duration+1024,96,128)[0] for i in range(12)])
                print(t,beta,start,duration,round(y[:,duration//128,8].mean(),3),
                      np.round(y[:,-1,1:8].mean(0),3),
                      (y[:,:,2].max(1)>.5).sum(),flush=True)
