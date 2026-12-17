"""Exhaustive smaller games with independent move generation, tree reduction and billing."""
from itertools import product
import numpy as np

from endings import samples,BILLS
from legacy import codes
from prizes import board_summary,forecast


def options(a,p):
    n=len(a)
    for i,j in zip(*np.where(a==0)):
        flips=[]
        for u,v in product(range(-1,2),repeat=2):
            if u==v==0:
                continue
            run=[]
            h,k=i+u,j+v
            while 0<=h<n and 0<=k<n and a[h,k]==-p:
                run.append((h,k))
                h,k=h+u,k+v
            if 0<=h<n and 0<=k<n and a[h,k]==p:
                flips.extend(run)
        if flips:
            z=a.copy()
            z[i,j]=p
            for h,k in flips:
                z[h,k]=p
            yield z


def end(x,aux,c):
    n=len(x[0][1])
    y=x[-1][1]
    a=board_summary(y[None])[0]
    mass=y.sum()
    corner=a[5]
    changes=[(p,(u*v==-1)) for (_,u),(p,v) in zip(x,x[1:])]
    flips=[(p,a.sum()) for p,a in changes if a.any()]
    spent=[p for p,a in changes if not a.any()]
    path=[sum(spent),sum(k for p,k in flips),max(k for p,k in flips),
          sum(p for p,k in flips),flips[-1][0],np.sum([k for _,k in changes],0).max(),
          sum(j*p*k for j,(p,k) in enumerate(flips,1))]
    amount=c@np.r_[a,path,aux]
    return np.r_[a,path,amount,mass>=.1*n*n,0<mass<=n,mass-n*corner,
                 -abs(mass-n),mass>0 and a[4]<0]


def check(n,seed):
    g=samples(n,seed,16,2,6)
    c=codes(n)
    eps=1e-6
    passes=0
    totals=0
    for i in range(len(g['x'])):
        x=g['x'][i]
        legal=list(options(x,1))
        for j in [0,1]:
            y=g['y'][i,j]
            assert any(np.array_equal(z,y) for z in legal)
            aux=forecast(y[None])[0]
            trials=np.array([0.,.5,1.,eps])[:,None,None]
            def recurse(hist,p,skipped):
                nonlocal passes,totals
                if skipped==2:
                    totals+=1
                    f=end(hist,aux,c)
                    return np.broadcast_to(np.array([f,-f]),(4,2,len(f))),0,1,1
                q=list(options(hist[-1][1],p))
                if not q:
                    passes+=skipped==0 and (hist[-1][1]==0).any()
                    values,h,k,l=recurse(hist+[(p,hist[-1][1])],-p,skipped+1)
                    return values,h,k+1,l
                v,h,k,l=zip(*(recurse(hist+[(p,m)],-p,0) for m in q))
                value=trials*p*np.max(np.array(v)*p,axis=0)+(1-trials)*np.mean(v,0)
                return value,np.mean(h)+p*(len(q)-1),sum(k)+1,sum(l)
            q,h,nodes,leaves=recurse([(0,x),(1,y)],-1,0)
            assert np.allclose(g['tally'][i,j],[nodes,leaves,h])
            reference=np.stack([q[0,0],q[1,0],q[1,1],q[2,0],q[2,1]])
            errors=np.max(abs(reference-g['v'][i,j,:5]),axis=0)>1e-5
            if errors.any():
                print(i,j,list(np.array(BILLS)[errors]),reference[:,errors],g['v'][i,j,:5][:,errors])
                raise AssertionError('values')
            dpi=(q[3]-q[0])/eps
            assert np.allclose(g['v'][i,j,5:],[(dpi[0]-dpi[1])*.5,dpi.mean(0)],atol=.002,rtol=.0001)
    print('independent enumeration',n,totals,'leaves',passes,'nonfull passes',flush=True)


if __name__=='__main__':
    for s in (8,12):
        check(s,s*117)
