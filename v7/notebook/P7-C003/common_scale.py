"""Which part of the joint decision can pure concern for truth buy?
Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from compact import gap,boundary,gain
from rival_stats import fetch,N,CASH,TRUTH,COST,SCALE
from measure import table


def ray(x,y,offset,sign):
    # d is signed correctness, measured as correct minus incorrect.
    d=np.round(sign*(TRUTH[:,None]-TRUTH[None,:]),8).ravel()
    edges=[0.]+[SCALE*5/j for j in range(10,0,-1)]
    best=np.full(N,-np.inf)
    opt=np.zeros(N)
    for l,h in zip(edges,edges[1:]):
        active=abs(d)*(l+h)*.5<SCALE
        fixed=np.where(active,0.,np.sign(d)*SCALE)
        r=d*active
        # U_i(z)=c_i+b_i z-k z^2 on this interval.
        c=gain(x,fixed[None,:])-offset[0]
        e=gain(y,fixed[None,:])-offset[1]
        a=(x*r).mean(1)/(2*SCALE)
        b=(y*r).mean(1)/(2*SCALE)
        quad=(r*r).mean()/(4*SCALE)
        cross=np.divide(e-c,a-b,out=np.zeros(N),where=abs(a-b)>1.e-14)
        for val in [cross,a/(2*quad),b/(2*quad),np.full(N,l),np.full(N,h)]:
            z=np.clip(val,l,h)
            score=np.minimum(c+a*z,e+b*z)-quad*z**2
            opt=np.where(score>best,z,opt)
            best=np.maximum(best,score)
    bids=d*opt[:,None]
    qual=.5+.5*(d*sign*(bids.clip(-SCALE,SCALE)+SCALE)/(2*SCALE)).mean(1)
    assert np.max(abs(best-np.minimum(gain(x,bids)-offset[0],
                                       gain(y,bids)-offset[1])))<1.e-10
    return best,opt,qual


def run(work):
    out=[]
    records=[]
    for j in [4,0,5,1,13,12]:
        manager,forecast=fetch(work,j)
        both=gap(manager).reshape(2*N,-1)
        x,y=both[::2],both[1::2]
        accuracy=gap(np.tile(.8*TRUTH,(2*N,1))).reshape(2*N,-1)
        best=gain(both,both)
        vote=gain(both,gap(CASH).reshape(2*N,-1))
        pure=gain(both,accuracy)
        for method,base in [('cash',vote),('best',np.maximum(vote,pure)),('self',best)]:
            offset=base[::2],base[1::2]
            globalopt=boundary(x,y,offset)
            optimum=globalopt['bound']
            for sign in [1,-1]:
                v,c,q=ray(x,y,offset,sign)
                assert np.max(v-optimum)<1.e-9
                simple=v>COST
                deal=optimum>COST
                delta=optimum-v
                if method=='cash' and sign==1:
                    for i in range(N):
                        records.append(dict(job=j,pair=i,w=c[i],possible=optimum[i],simple=v[i],
                            cost=delta[i],adopt=int(simple[i]),quality=q[i]))
                # Universal scale .15, fixed after earlier price observations.
                z=.15*sign*np.round((TRUTH[:,None]-TRUTH[None,:]).reshape(1,-1),8)
                fixed=np.minimum(gain(x,z)-offset[0],gain(y,z)-offset[1])
                assert np.all(v>=fixed-1.e-9)
                out.append(dict(job=j,baseline=method,sign=sign,
                     maxprice=optimum.mean(),ray=v.mean(),average_loss=delta.mean(),
                     p90=np.quantile(delta,.90),close=(delta<.001).mean(),
                     possible=deal.mean(),paid=simple.mean(),lost=(deal&~simple).mean(),
                     universal=(fixed>COST).mean(),weight=c.mean(),
                     low=np.quantile(c,.10),median=np.median(c),high=np.quantile(c,.90),
                     correct=q.mean(),effect=((q-.5)*simple).mean()))
    table(work,'common_scale',out)
    table(work,'common_individual',records)


if __name__=='__main__':
    run(Path(sys.argv[1]))
