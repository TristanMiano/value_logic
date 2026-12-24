"""Learn on six vacancies. Give pupils their own goals on seven."""
import os
for var in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[var]='1'
import argparse
from pathlib import Path
import time
import hashlib
import numpy as np

import league as L
import archive as A
from field import table,save,one_bound
import teacher as T
import shallow
import other

PIECES = (8,26)
WIDTHS = (64,128)
TASKS = range(1,31)
FIT = 4100
ENROLL = 256
PROBE = 256
EXAM = 1024
TINY = 16
FEE = .002
BASE = ('input','reply','reply2','rule','poly','trained_short')
S = len(T.SCHOOLS)


def key(n,index,k):
    return int(np.random.SeedSequence([991717,n,index,k]).generate_state(1)[0])


def data(n,index,k,count,left,style=0):
    return L.generate(n,count,left,key(n,index,k),style)


def fingerprint(prefix,fh):
    views=[np.rot90(prefix,k,(1,2)) for k in range(4)]
    views+=[z[:,::-1] for z in views]
    for j in range(len(prefix)):
        fh.write(hashlib.blake2b(min(z[j].tobytes() for z in views),digest_size=16).digest())


def masks(y,b):
    p=T.blocks(b)
    return (y*p[...,None]).sum(1), y.max(1)


def report(a,word,y):
    h,t=T.benefit(a,y,word)
    return h.sum(-1)/t.sum()


def score_ground(x,w,y):
    """Infer a new job preference with a separately fitted affine reader."""
    a = T.ridge(x[:ENROLL],w[:ENROLL],y[:ENROLL])
    trial=T.choose(x[ENROLL:]@a,w[ENROLL:])
    tiny=T.ridge(x[:TINY],w[:TINY],y[:TINY])
    short=T.choose(x[ENROLL:]@tiny,w[ENROLL:])
    return trial,short


def plain(x,w,y,one,two,other):
    """Alternatives requiring immediate features or some direct search."""
    valid=x[:ENROLL][w[:ENROLL]!=0]
    h=(x-valid.mean(0))/valid.std(0).clip(.01)
    a=np.triu_indices(h.shape[-1])
    z1,z2=A.read(one,TASKS),A.read(two,TASKS)
    x2=np.concatenate((h,h[...,a[0]]*h[...,a[1]]),-1)
    inferred=[]
    for z in (h,x2,np.concatenate((h,z1,z2),-1)):
        inferred.append(score_ground(z,w,y))
    policies=[]
    for u in (z1,z2):
        # A tie goes to the first action in the random menu.
        policies.append(T.choose(u[ENROLL:],w[ENROLL:]))
    return np.array([[inferred[0][k],policies[0],policies[1],other,
                      inferred[1][k],inferred[2][k]] for k in (0,1)])


def transfer(h,word,y):
    c=T.ridge(h[:,:ENROLL],word[:ENROLL],y[:ENROLL])
    d=T.ridge(h[:,:TINY],word[:TINY],y[:TINY])
    x=h[:,ENROLL:]
    return np.stack([T.choose(x@a[:,None],word[ENROLL:]) for a in (c,d)])


def information(n,width,i):
    return dict(n=n,w=width,i=i)


def metrics(a,bits,y):
    return np.stack([report(a[x],bits,y) for x in (0,1)],axis=-1)


def payoff(candidates,w,y):
    """Gross gain per opening for each reader, by job."""
    return T.play(candidates,y) - masks(y,w)[0]


def purchases(candidates,w,y):
    """Use the school chosen on separate probes in fresh deployment."""
    first=payoff(candidates[:,:PROBE],w[:PROBE],y[:PROBE]).mean(-2)
    last=payoff(candidates[:,PROBE:],w[PROBE:],y[PROBE:]).mean(-2)
    # Experimenter's offers. Free raw and untrained alternatives,
    # one .002 fee per decision for a trained model. Shallow solver
    # and polynomial features are separate changes in opportunity.
    levels = [list(range(S))+[S], list(range(S+len(BASE)))]
    result={}
    for j,options in enumerate(levels):
        fee=np.where(np.arange(len(candidates))<T.NUM,FEE,0.)
        m=np.array(options)
        net=first[m]-fee[m,None]
        v=last[m]-fee[m,None]
        chosen=m[np.argmax(net.mean(-1))]
        flexible=m[np.argmax(net,axis=0)]
        result['select'+str(j)]=int(chosen)
        result['hired'+str(j)]=int(chosen<T.NUM)
        result['perrole'+str(j)]=(flexible<T.NUM).mean()
        result['benefit'+str(j)]=(last[chosen]-fee[chosen]-last[S]).mean()
        result['savings'+str(j)]=(last[flexible,np.arange(last.shape[-1])]-fee[flexible]-last[S]).mean()
        result['regret'+str(j)]=v.mean(-1).max()-(last[chosen]-fee[chosen]).mean()
        result['ideal'+str(j)]=int(m[np.argmax(v.mean(-1))]<T.NUM)
    return result


def estimate(inputs,materials,n,i,width,courses):
    w,x,y,base,extra=materials
    # A and B are independent. C and D isolate the effects of
    # initialization and the positions with matched optimizer draws.
    parameters=[(0,0,0),(1,1,1),(0,1,0),(1,0,0)]
    instants=[]
    viz=[]
    serves=[]
    later=slice(ENROLL+PROBE,None)
    yt,wt=y[later],w[later]
    row=information(n,width,i)
    unusual=[]
    for data_id,seed,stream in parameters:
        u,word=inputs[data_id]
        model=T.Trained(u,word,courses,key(n,i,31+seed),key(n,i,41+stream),width)
        hidden1,hidden2,prices=model.read(x)
        # First three curricula train only output slot zero.
        prices[:3]=prices[:3,:,:,:1]
        choice=[transfer(z,w,y) for z in (hidden1,hidden2,prices)]
        if len(unusual)<2:
            unusual.append(fresh_roles(hidden2, w, extra))
        viz.append([hidden1[:,later],hidden2[:,later]])
        serves.append(np.stack(choice))
        instants.append(prices[:,later])
    cmp=[]
    qual=[]
    scores=[]
    for layer in range(2):
        for name,aa,bb in [('both',0,1),('data',0,3),('seed',0,2)]:
            r=T.stable(viz[aa][layer],viz[bb][layer],
                       serves[aa][layer,0,:,PROBE:],serves[bb][layer,0,:,PROBE:],wt,yt)
            for j,k in enumerate(T.SCHOOLS):
                unit=dict(**row,layer=layer+1,change_type=name,teacher=k)
                cmp.append({**unit,**{a:float(b[j]) for a,b in r.items()}})
    own,agree=T.own(instants[0],instants[1],wt,courses)
    own=np.r_[own,np.nan]
    agree=np.r_[agree,np.nan]
    for z in range(2):
        # Last hidden, first hidden, fitted reader of outputs, direct imitation.
        acts=serves[z]
        q=np.stack([metrics(acts[k,:,:,PROBE:],wt,yt) for k in (0,1,2)])
        imit=T.choose(instants[z][:T.NUM],wt)
        game=yt
        g0,goal=masks(yt,wt)
        score=np.zeros(S)
        for k in range(T.NUM):
            vals=T.play(imit[k].T[:,:,None].repeat(len(TASKS),axis=2),game)
            score[k]=(vals.mean(0)-g0).sum()/(goal-g0).sum()
        for j,t in enumerate(T.SCHOOLS):
            a=dict(**row,fit=z,teacher=t,own=own[j],own_agree=agree[j],
                   first=q[0,j,0],early=q[0,j,1],last=q[1,j,0],tiny=q[1,j,1],
                   output=q[2,j,0] if j<T.NUM else np.nan,
                   copy=score[j] if j<T.NUM else np.nan,
                   other=unusual[z][j,0],path=unusual[z][j,1])
            scores.append(a)
        candidates=np.concatenate((acts[1,0],base[0]),0)
        qual.append(dict(**row,fit=z,**purchases(candidates,w[ENROLL:],y[ENROLL:])))
    return cmp,qual,scores



def fresh_roles(h,w,roles):
    v=roles
    cost=T.ridge(h[:,:ENROLL],w[:ENROLL],v[:ENROLL])
    p=slice(ENROLL+PROBE,None)
    d=T.choose(h[:,p]@cost[:,None],w[p])
    x=v[p]
    active=w[p]
    if d.ndim==2:
        d=d[None]
    avg=(x*T.blocks(active)[...,None]).sum(1)
    best=np.where((active!=0)[...,None],x,-np.inf).max(1)
    gain=(T.play(d,x)-avg).sum(1,dtype=np.float64)
    base=(best-avg).sum(0,dtype=np.float64)
    rate=np.divide(gain,base,out=np.zeros_like(gain),where=base>1e-5)
    return np.stack([rate[:,:8].mean(-1),rate[:,8:].mean(-1)],axis=-1)


def one(args):
    n,i,outpath=args
    tic=time.time()
    first=data(n,i,1,FIT,6)
    second=data(n,i,2,FIT,6)
    practice=data(n,i,3,ENROLL+PROBE,7)
    left=data(n,i,4,EXAM//2,7,1)
    right=data(n,i,5,EXAM//2,7,-1)
    pick=data(8,i,6,1024,6)
    with open(outpath,'wb') as fh:
        for part in (first,second,practice,left,right):
            fingerprint(part[0],fh)
        if n==8:
            fingerprint(pick[0],fh)
    u,m,w,x,count=[np.concatenate(z) for z in zip(practice,left,right)]
    tasks=A.read(w,TASKS)
    extra=other.extras(u,m)
    band=np.searchsorted([-n+1,0,1,n],extra[:,:,0],side='right')
    reverse=np.searchsorted([-n+1,0,1,n],extra[:,:,1],side='right')
    assert np.array_equal(A.scores(w,[A.reward(A.ASC),A.reward(A.DESC)]),
                          np.stack([band,reverse],-1)/4*(w!=0)[...,None])
    greedy,_=A.select(pick[2],5)
    rng=np.random.default_rng(key(8,i,7))
    random=[A.ORDERS[j] for j in rng.choice(120,10,replace=False)]
    courses=T.curricula(greedy,random)
    terms=first[-1].sum((0,1))+second[-1].sum((0,1))+count.sum((0,1))
    if n==8:
        terms+=pick[-1].sum((0,1))
    one,two,nodes=shallow.short(u,m)
    valid=(w!=0)
    margin=np.rint(x[...,0]*n).astype(int)
    immediate=A.read(L.END[np.searchsorted([-n+1,0,1,n],margin,side='right')],TASKS)
    baseline=T.choose(immediate[ENROLL:],w[ENROLL:])
    raw=plain(x,w,tasks,one,two,baseline)
    q=metrics(raw[:,:,PROBE:],w[ENROLL+PROBE:],tasks[ENROLL+PROBE:])
    base=dict(n=n,i=i,openings=int(valid.sum()+(first[1]>=0).sum()+(second[1]>=0).sum()),
              trials=int(terms[0]),leaves=int(terms[1]),
              exact=int(count.sum((0,1))[0]),shallow=nodes)
    for k,tag in enumerate(BASE):
        base[tag]=q[k,0]
        base[tag+'_tiny']=q[k,1]
    valid=x[:ENROLL][w[:ENROLL]!=0]
    raw_h=(x-valid.mean(0))/valid.std(0).clip(.01)
    base['other'],base['path']=fresh_roles(raw_h[None],w,extra)[0]
    comparisons,choices,schools=[],[],[]
    for width in WIDTHS:
        v,market,fits=estimate([(r[3],r[2]) for r in (first,second)],
                               (w,x,tasks,raw,extra),n,i,width,courses)
        comparisons+=v
        choices+=market
        schools+=fits
    print(n,i,'done',round(time.time()-tic,2),flush=True)
    return comparisons,choices,schools,base
def run():
    import concurrent.futures
    from aggregate import write
    parser=argparse.ArgumentParser()
    parser.add_argument('scratch',type=Path)
    parser.add_argument('--out',type=Path,default=Path(__file__).parent/'tables')
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--pilot',action='store_true')
    args=parser.parse_args()
    args.scratch.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    indices=range(3,5) if args.pilot else range(2010,2074)
    todo=[(n,i,args.scratch/f'prefix{n}_{i}.bin') for i in indices for n in PIECES]
    with concurrent.futures.ProcessPoolExecutor(args.workers) as pool:
        results=list(pool.map(one,todo))
    keys=np.concatenate([np.fromfile(path,dtype='V16') for _,_,path in todo])
    print('Prefix duplicates',len(keys)-len(np.unique(keys)),'of',len(keys))
    write(results,args.out)


if __name__=='__main__':
    run()
