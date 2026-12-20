"""Same practical elicitation budget. Repeat early questions or refine the bids."""
from pathlib import Path
import argparse
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from forecast_gap import simulate,design,decode,read,score,HARBORS
from authority_vote import load
from paper_claim import basis,CASES
from support import child,stamp,save_means

MARKETS=('uniform','renewed','trial','credits')
# Harbor count, bits of each ratio, repeats before aiming, protected bits.
SCHEDULES={'many':(9,16,1,0),'care':(5,12,3,7),'all':(4,11,3,11),
           'few':(5,12,1,0),'physical':(9,16,1,0)}


def noise(w,m,aim,depth,p,rng):
    """The machine first chooses an action. Each reported choice may then reverse."""
    cost=0
    def response(diff,reps):
        nonlocal cost
        y=(w*diff).sum(-1)>=0
        # One uniform supports the same report-law interventions across p.
        swings=sum((rng.random(y.shape)<p).astype(np.int8) for _ in range(reps))
        cost+=reps
        return np.logical_xor(y,swings>reps//2)
    c=np.eye(4)
    signs=[np.where(response(x,aim)[...,None],x,-x) for x in c]
    head=signs[0]
    for z in signs[1:]:
        head=np.where(response(head-z,aim)[...,None],head,z)
    # Identify the three non-pivot components in each query separately.
    others=np.argsort(abs(head),axis=-1,kind='stable')[...,:3]
    bids=head.copy()
    for k in range(3):
        j=others[...,k]
        lo=-np.ones(j.shape)
        hi=np.ones(j.shape)
        for index in range(m):
            point=(lo+hi)*.5
            r=response(c[j]-head*point[...,None],3 if index<depth else 1)
            lo,hi=np.where(r,point,lo),np.where(r,hi,point)
        np.put_along_axis(bids,j[...,None],((lo+hi)*.5)[...,None],axis=-1)
    return bids,cost*w.shape[1]


def run(job):
    src,k,tag,context,plan,p=job
    agents,seeds=load(src,tag)
    mix=basis(CASES[tag][5])
    view=basis(0) if plan=='physical' else mix
    g=simulate(agents,context,mix=mix)
    n,m,aim,depth=SCHEDULES[plan]
    mat=design(HARBORS if n==9 else HARBORS[[0,2,4,6,8] if n==5 else [0,2,6,8]])
    shown=np.tanh(mat@g)@mix@view.T
    truth=read(g,context)@mix
    rng=np.random.default_rng(child(k,int(context>0),list(SCHEDULES).index(plan)))
    observations,cost=noise(shown,m,aim,depth,p,rng)
    assert cost<=990
    prediction=read(decode(mat,observations,stable=True),context)@view
    values=score(truth,prediction)
    return [dict(task=tag,seed=key,port=context,plan=plan,p=p,cost=cost,
                 **{a:b[i] for a,b in values.items()}) for i,key in enumerate(seeds)]


def collect(src,k,pilot):
    cases=[(src,k,t,h,s,p) for h in (-.75,.75) for t in MARKETS
           for s in SCHEDULES for p in (0.,.01,.04)
           if s!='physical' or (t=='trial' and p==0.)]
    with ProcessPoolExecutor(max_workers=9) as pool:
        data=[]
        for i,rows in enumerate(pool.map(run,cases)):
            data+=rows
            if i%10==0:
                print(i,len(cases),flush=True)
    name='tremble0' if pilot else 'tremble'
    stamp(src,name,**{k:[r[k] for r in data] for k in data[0]})
    save_means(src,name,data,('task','plan','p'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('--pilot',action='store_true')
    a=p.parse_args()
    collect(a.src,23000 if a.pilot else 23001,a.pilot)
