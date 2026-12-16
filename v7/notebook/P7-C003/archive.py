"""Rule inheritance through individual seat contests, P7-C003, Codex (GPT-6)."""
from pathlib import Path
import numpy as np
from numba import njit,prange,get_num_threads,set_num_threads
from measure import table,interval
import sys

SETTINGS=[('share',.8,.2,0),('local',.2,.8,0),('even',.5,.5,0),
          ('wide',.6,0.,0),('narrow',0.,.6,0),('high',.9,.9,0),
          ('same',1.,1.,0),('coin',.8,.2,2),
          ('share_rank',.8,.2,1),('local_rank',.2,.8,1),('even_rank',.5,.5,1)]
MEASURES=('value','var','plus','minus','cost','small','pay','high','selection','change','distance')
DATES=(1,10,50,100,200,500,1000,2000,3500,4000)


@njit
def action(b,sign):
    x=(2*np.random.random()-1)*sign
    v=1. if np.random.random()<.5 else -1.
    if x+v*b>=0.:
        return x,v
    return 0.,0.


@njit
def entrants(pool,r,q,sign):
    n=len(pool)
    i=int(np.random.random()*n)
    j=i if np.random.random()<r else int(np.random.random()*n)
    xi,vi=action(pool[i],sign)
    xj,vj=action(pool[j],sign)
    left=xi+vj
    if np.random.random()<q:
        return i,j,left-xj-vi
    k=int(np.random.random()*n)
    g=k if np.random.random()<r else int(np.random.random()*n)
    xk,vk=action(pool[k],sign)
    xg,vg=action(pool[g],sign)
    return i,k,left-xk-vg


@njit
def lottery(diff,model):
    if model==1:
        return 1. if diff>0 else (0. if diff<0 else .5)
    return .5 if model==2 else .5+diff*.125


@njit
def vary(val,chance,size):
    if np.random.random()<chance:
        val+=size*np.random.standard_normal()
        while val>1. or val< -1.:
            val=2.-val if val>1. else -2.-val
    return val


@njit
def run(r,q,model,seats,mutation,scale,seed,sign):
    np.random.seed(seed)
    pool=np.zeros(seats)
    child=pool.copy()
    history=np.zeros((len(DATES)+1,len(MEASURES)))
    ptr=0
    for t in range(1,4001):
        du,dv,dx=0.,0.,0.
        for p in range(seats):
            i,j,advantage=entrants(pool,r,q,sign)
            k=i if np.random.random()<lottery(advantage,model) else j
            child[p]=vary(pool[k],mutation,scale)
            du+=pool[k]-pool[p]
            dv+=child[p]-pool[k]
            dx+=abs(child[p]-pool[k])
        pool,child=child,pool
        if t==DATES[ptr] or t>3500:
            b=pool.mean()
            z=.25*pool**2
            numbers=np.array([b,pool.var(),(pool>.35).mean(),(pool<-.35).mean(),
                z.mean(),(z>.01).mean(),(z>.04).mean(),(z>.10).mean(),
                du/seats,dv/seats,dx/seats])
            if t==DATES[ptr]:
                history[ptr]=numbers
                ptr+=1
            if t>3500:
                history[-1]+=numbers/500.
    return history


@njit(parallel=True)
def sample(r,q,model,seats,mutation,scale,base,count):
    p=np.empty((count,2,len(DATES)+1,len(MEASURES)))
    for k in prange(count):
        for j in range(2):
            p[k,j]=run(r,q,model,seats,mutation,scale,base+2*k+j,2*j-1.)
    return p


def runset(work,subset):
    set_num_threads(min(get_num_threads(),6))
    for i,(label,r,q,model) in enumerate(SETTINGS):
        if label not in subset and 'all' not in subset:
            continue
        a=sample(r,q,model,256,.04,.12,72890013+10000*i,64)
        print(label,a[:,:,-1,0].mean(),flush=True)
        np.save(work/f'archive_{label}.npy',a)


def results(work):
    rows=[]
    scores={}
    for label,r,q,model in SETTINGS:
        X=np.load(work/f'archive_{label}.npy')
        scores[label]=dict(zip(MEASURES,X[:,:,-1].transpose(2,0,1)))
        target=(r-q)/(1-r*q) if r*q<1. and model!=2 else np.nan
        for date,v in zip(DATES+('late',),np.moveaxis(X,2,0)):
            group=v[:,:,0]
            stats=v.mean(axis=(0,1))
            rows.append(dict(method=label,r=r,q=q,age=date,linear=target,
                        **dict(zip(MEASURES,stats)),between=group.std(),
                        both=(group.min(1)>.35).mean(),reverse=(group.max(1)<-.35).mean(),
                        left=group[:,0].mean(),right=group[:,1].mean()))
    table(work,'archive',rows)
    mean=lambda key:scores[key]['value'].mean(axis=1)
    both=lambda key:(scores[key]['value'].min(axis=1)>.35)*1.
    err=lambda name,target:np.abs(scores[name]['value']-target).mean(axis=1)
    tests=[('share',mean('share'),'>',.45),('local',mean('local'),'<',-.45),
           ('error',.5*(err('share',5./7)+err('local',-5./7)),'<',.2),
           ('joint',both('share'),'>',.8),
           ('beats',both('share')-both('coin'),'>',.45),
           ('pay',scores['share']['pay'].mean(axis=1),'>',.55),
           ('cost',scores['share']['cost'].mean(axis=1),'>',.06),
           ('wide',mean('share')-mean('wide'),'within',.25)]
    rows=[]
    for key,x,relation,target in tests:
        z=interval(x,len(tests))
        ok={'<':z['upper']<target,'>':z['lower']>target,
            'within':max(abs(z['lower']),abs(z['upper']))<target}[relation]
        rows.append(dict(test=key,**z,relation=relation,threshold=target,cleared=int(ok)))
    table(work,'archive_tests',rows)


if __name__=='__main__':
    work=Path(sys.argv[1])
    if sys.argv[2:]:
        runset(work,sys.argv[2:])
    else:
        results(work)
