"""Fresh lottery comparison. Only terminal prices are paid observations."""
import os
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[v]="1"
from gate import Job,rng,ball
from bridge import Plan,train_books
from gate_cases import intervention,rms
from gate_pilot import blind
import numpy as np
import argparse
import csv


def training(seed):
    for name,dim,width,rules in [
        ("tight",4,24,("base","within","across","point","localself","self")),
        ("more",12,24,("localself","self")),
        ("linear",4,0,("base",))]:
        items=[Plan(Job(seed,"count",t),rule) for rule in rules for t in (False,True)]
        _,fits=next(train_books(items,dim=dim,reader=width,steps=3072))
        for model,item in zip(fits,items):
            yield name+"_"+item.rule,model


def region(f):
    # Self-diagnostic, no correct labels or physical axes. The
    # maximum norm of a piecewise affine path occurs at a breakpoint.
    a=f.earlier(np.zeros(4))
    b=f.combine(a,a)
    x=ball(rng(f.job.seed,318),2048)
    h=f.earlier(x)
    raw=f.quotes(h)
    matrix=np.linalg.lstsq(np.column_stack([raw,np.ones(len(x))]),x,rcond=None)[0]
    points=np.array([0.,1.])
    if len(f.params[2])>2:
        v,w=f.params[2][:2]
        init=a@v+w
        diff=(b-a)@v
        points=np.r_[points,-init[diff!=0]/diff[diff!=0]]
        points=np.unique(points[(points>=0.)&(points<=1.)])
    vals=f.quotes(a+points[:,None]*(b-a))
    implied=np.linalg.norm(vals@matrix[:-1]+matrix[-1],axis=1)
    return dict(excursion=max(implied),ends=max(implied[0],implied[-1]),
                breaks=len(points)-2,gap=rms(a-b)/rms(h-a))


def trial(f,n=2048):
    g=rng(f.job.seed,314)
    x,y=ball(g,n),ball(g,n)
    o=f.job.orient
    q=(x@o)*(y@o)
    result=f.combine(f.earlier(x),f.earlier(y))
    natural=f.earlier(q@o.T)
    x0,x1,x2,y0=blind(f.job,n,source=317)
    old=f.combine(f.earlier(x0),f.earlier(x1))
    forecast=f.quotes(f.combine(old,f.earlier(x2)))[:,0]
    miss=np.where(abs(forecast)<=1.e-9,.5,(forecast*y0<0).astype(float))
    return dict(mismatch=rms(natural-result)/rms(f.earlier(x)),
                primitive=rms(f.quotes(f.earlier(x))-(x@o)@(f.job.factors.T/4.)),
                previous=rms(f.quotes(result)-q@(f.job.factors.T/4.)),
                margin=np.mean(abs(y0)),correct=1-miss.mean(),lost=(abs(y0)@miss)/abs(y0).sum(),
                loss=abs(y0)@miss/n,mae=np.mean(abs(forecast-y0)))


def run(seed):
    rows=[]
    for name,f in training(seed):
        info={**region(f),**trial(f),**intervention(f)}
        rows.append(dict(seed=seed,rule=name,twin=int(f.job.twin),
                         **{k:format(v,".12g") for k,v in info.items()}))
    print("done",seed,flush=True)
    return rows


if __name__=="__main__":
    from multiprocessing import Pool
    p=argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--first",type=int,default=93101)
    p.add_argument("--n",type=int,default=24)
    a=p.parse_args()
    writer=None
    with Pool(a.workers) as pool,open(a.out,"x",newline="") as f:
        for rows in pool.imap(run,range(a.first,a.first+a.n)):
            if writer is None:
                writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
                writer.writeheader()
            writer.writerows(rows)
            f.flush()
