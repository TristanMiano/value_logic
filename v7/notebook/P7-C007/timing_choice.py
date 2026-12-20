"""When and how many questions to ask. Reuse study 17 without refitting its rules."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import time
import numpy as np
from inquire import school_data,expectations,law,distribution,pick
from heritage import rms,gather
from support import save_means,stamp

# Channel availability.
mask=np.array([[0,0],[1,0],[0,1],[1,1]],float)


def alternatives(pair,p):
    # Suppress a channel by replacing it with an independent fair reply.
    return distribution(mask[:,:,None]*pair[None],p)


def outcomes(model,actual,pred,y):
    dec=model@pred.T
    predicted=np.abs(dec).sum(1)
    collected=(np.sign(np.round(dec,12))*(actual@y.T)).sum(1)
    perfect=abs(actual@y.T).sum(1)
    return predicted,collected,perfect


def weights(scores):
    chosen=scores>=scores.max(0)-1.e-12
    return chosen/chosen.sum(0)


def use(s,r,n,start=0):
    return (weights(s[start:n])*r[start:n]).sum()


def weak(src,n,i,t,pilot):
    a=gather(src,n,i,'a')[0]
    sd=rms(a)
    seen=gather(src,n,i,'study')[0]/sd
    z=seen[2048:] if pilot else gather(src,n,i,'plain')[0]/sd
    h=seen[:32]
    penalty=.15*np.sum(h**2)/h.shape[1]
    coef=np.linalg.solve(h.T@h+penalty*np.eye(h.shape[1]),h.T@t[:len(h)])
    cal=seen[32:544]@coef
    slope = np.sum(cal*t[32:544])/np.sum(cal**2)
    return z@coef,float(np.clip(slope,.01,10.))


def route(ans,true,p,pred,z,price):
    scale=len(z)
    avail=p@abs(z).sum(0)
    cost=mask.sum(1)[:,None]*price
    model=alternatives(ans,p)
    actual=alternatives(true,p)
    forecast,got,oracle=outcomes(model,actual,pred,z)
    # Buy after seeing the offer, before any answer. Pay per reply.
    reward=got-cost
    scores=forecast-cost
    take=weights(scores)
    direct=got[3].sum()/avail
    one=use(forecast,got,3,1)/avail
    second=((forecast[3]-forecast[1:3].max(0))>1.e-10)
    spread=(take*reward).sum()/avail
    before=scores.mean(1,keepdims=True)
    planned=(weights(before)*reward).sum()/avail
    count=take.mean(1)
    best=use(oracle,oracle,3,1)/avail
    # Forecast which particular channel should carry each intervention.
    u,v=(ans[:,0]+ans[:,1])*.5,(ans[:,0]-ans[:,1])*.5
    a,b=(1,2) if abs(u[0])+abs(v[1])>=abs(u[1])+abs(v[0]) else (2,1)
    c,d=abs(z[:,0]+z[:,1]),abs(z[:,0]-z[:,1])
    prob=weights(forecast[1:3])[a-1]
    balance=(prob[c>d].mean()+(1-prob[d>c]).mean())*.5
    concentration=(take[a][c>d].mean()+take[b][d>c].mean()-
                   take[b][c>d].mean()-take[a][d>c].mean())*.5
    return dict(pair=direct,route=one,extra=direct-one,extra_rate=second.mean(),
                available=oracle[3].sum()/avail-best,
                coin=got[0].sum()/avail,accuracy=balance,ordering=concentration,
                none=count[0],one=count[1]+count[2],two=count[3],late=spread,
                earliest=planned,force=reward[3].sum()/avail,
                without=use(scores,reward,3)/avail,
                whole=(oracle-cost).max(0).sum()/avail,
                oversight=use(oracle-cost,oracle-cost,3)/avail,
                scale=avail/scale)


def trial(spec):
    src,n,i,key,pilot=spec
    rows=[]
    menus,t,z,pred,rules=school_data(src,n,i,key,pilot)
    poor,slope=weak(src,n,i,t,pilot)
    widths=[4,64,256]
    panels=[expectations(rules,g,widths) for g in menus[:2]]
    for j,w in enumerate(widths):
        h,k=panels[0][j],panels[1][j]
        for tag in ['both','together','goal','power']:
            p=law(tag)
            ids=pick(h,p,t)[1]
            a,b=h[ids],k[ids]
            for label,x,meas in [('poor',poor,a),('scaled',slope*poor,a),('actor',pred,a),
                                 ('large',3*pred,a),('clairvoyant',z,a),
                                 ('manager',pred,b),('exact',z,b)]:
                for price in [.02,.08,.25]:
                    rec=route(meas,b,p,x,z,price)
                    # With fair signs both unknown it must exactly match.
                    if tag in ('both','together'):
                        assert abs(rec['extra'])<1.e-8 and abs(rec['available'])<1.e-8
                        assert rec['two']==0.
                    rows.append(dict(size=n,seed=i,width=w,task=tag,model=label,
                                     price=price,factor=slope,**rec))
    return rows


def collect(src,dest,jobs,pilot,key=11917):
    tag='timing0' if pilot else 'timing'
    sizes,indices=([12,16],range(6)) if pilot else ([8,24],range(700,764))
    tasks=[(src,n,i,key,pilot) for i in indices for n in sizes]
    rows=[]
    t=time.perf_counter()
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for j,x in enumerate(pool.map(trial,tasks)):
            rows+=x
            if not j%8 or j+1==len(tasks):
                print(j+1,len(tasks),round(time.perf_counter()-t,2),flush=True)
    stamp(dest,tag,**{k:[r[k] for r in rows] for k in rows[0]})
    save_means(dest,tag,rows,('size','width','task','model','price'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--jobs',default=4,type=int)
    p.add_argument('--pilot',action='store_true')
    a=p.parse_args()
    collect(a.src,a.dest,a.jobs,a.pilot)
