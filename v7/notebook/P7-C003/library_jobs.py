"""Decide which appraisal to adopt on fresh trials and test privately."""
from pathlib import Path
import argparse
import numpy as np
import library as L
from reader import learn,reader


def fitted(data,seeds,depth,local,width=24,steps=384,offset=4):
    if depth:
        weights=learn(data,seeds,local,width,depth,steps,offset=offset)
        return reader(weights)
    return L.ordered(L.sorted_fit(data,local))


def sale(model,agents,d):
    # Evaluate a different observation history for each learner.
    # Repeating via model(z) would include cross evaluations, so process
    # chunks and take the matched diagonal only.
    w,z,y=agents
    K=len(w)
    h=model(z)[np.arange(K),np.arange(K)]
    b=np.clip((w*h).sum(axis=-1),0.,1.)
    receipts=y.sum(axis=-1)
    gross=(b*receipts).mean(axis=-1)
    spent=.5*(b*b).mean(axis=-1)
    return np.stack([gross,spent],axis=-1)


def check_sale(seed,d,size=512,n=64):
    return L.batches(seed+543208,d,n,size)


def oracle_test(model,seed,d,n):
    X=L.questions([seed,n,87],512,d,n)
    w,z=L.view(X)
    q=L.payoff(model,w,z)
    truth=np.stack([L.target(w,z,sgn) for sgn in [1,-1]])
    return q,truth


def simulate(model,agent_seeds,d):
    sale_data=check_sale(agent_seeds,d)
    trial=sale(model,sale_data,d)
    diag=L.inverse(model,L.control(d))
    quotes,errors=[],[]
    for i,k in enumerate(agent_seeds[::2]):
        sl=slice(2*i,2*i+2)
        for n in (2,d):
            q,t=oracle_test(model,int(k),d,n)
            quotes.append(q[sl])
            errors.append(t)
    def stack(rows):
        a=np.stack(rows).reshape(len(rows)//2,2,2,-1)
        return a.swapaxes(1,2).reshape(len(rows),2,-1)
    Q,T=stack(quotes),stack(errors)
    return dict(sale=trial,probe=diag,Q=Q,T=T)


def job(d,depth,marked,width=24,n=64,steps=384,pairs=96,
        start=1936553,answers=2,clean=False,chunk=8,samples=512):
    out=[]
    for j in range(0,2*pairs,chunk):
        seeds=start+54009*d+np.arange(j,min(j+chunk,2*pairs))
        data=L.batches(seeds,d,n,samples,answers)
        if clean:
            w,z,_=data
            sign=np.tile([1.,-1.],len(seeds)//2)
            y=w*np.max(z*sign[:,None,None,None],axis=-1)/d
            if answers==2 and not marked:
                # Match exact expectations; remove even outcome noise.
                y=w*0.+(z.max(axis=-1)-z.min(axis=-1))*w/(2*d)
            data=w,z,y
        model=fitted(data,seeds,depth,marked,width,steps)
        out.append(simulate(model,seeds,d))
    return {k:np.concatenate([a[k] for a in out]) for k in out[0]}


def save(dest,name,d,depth,marked,**kwargs):
    out=job(d,depth,marked,**kwargs)
    assert all(np.isfinite(v).all() for v in out.values())
    assert np.allclose(out['probe'][:,0],0.)
    path=dest/f'lib_{name}_{d}_{depth}_{marked}.npz'
    np.savez(path,**out)
    print(path.name,flush=True)


if __name__=='__main__':
    L.tests()
    p=argparse.ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('--dim',type=int,default=0)
    p.add_argument('--depth',type=int,default=-1)
    p.add_argument('--label',default='primary')
    args=p.parse_args()
    kw={'primary':{},'clean':dict(clean=True),'small':dict(width=5),
        'less':dict(n=4),'ternary':dict(answers=3)}
    for d in ([args.dim] if args.dim else (3,5)):
        for layer in ([args.depth] if args.depth>=0 else (2,1,0)):
            for marked in (1,0):
                save(args.work,args.label,d,layer,marked,**kw[args.label])
